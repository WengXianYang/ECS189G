"""Development -> frozen persona selection -> full test. No GPU imports here."""
from pathlib import Path
import uuid

import experiment as exp

SELECTION_RULE = "highest-dev-accuracy; ties=lexicographically-smallest-persona-id; v1"


def choose_persona(report, personas, dev_run_id):
    """Uses only a complete development report; control/ensemble cannot win."""
    if not report.get("complete") or report.get("remaining_calls") != 0:
        raise ValueError("Persona selection requires every development call to succeed")
    groups = {g["group"]: g for g in report["groups"]}
    candidates = []
    for persona in personas:
        if persona["kind"] != "persona":
            continue
        score = groups[persona["id"]]
        if score["partial_run"] or score["complete_pairs"] != score["expected_pairs"] or score["accuracy"] is None:
            raise ValueError("Incomplete persona score; refusing selection")
        candidates.append({"persona_id": persona["id"], "accuracy": score["accuracy"],
                           "correct_pairs": round(score["accuracy"] * score["complete_pairs"]),
                           "complete_pairs": score["complete_pairs"]})
    if not candidates:
        raise ValueError("No individual personas to select")
    candidates.sort(key=lambda c: (-c["accuracy"], c["persona_id"]))
    winner = candidates[0]["persona_id"]
    return {"schema_version": 1, "rule": SELECTION_RULE, "dev_run_id": dev_run_id,
            "selected_persona": next(p for p in personas if p["id"] == winner),
            "ranking": candidates, "test_used_for_selection": False}


class OvernightWorkflow:
    def __init__(self, base, local_root, drive_relative, generation, store_factory,
                 persona_limit=7, checkpoint_every=20, max_attempts=3,
                 minimum_dev_successes=0, input_loader=None):
        self.base, self.local_root = Path(base), Path(local_root)
        self.drive_relative = list(drive_relative)
        self.generation = dict(generation)
        self.store_factory = store_factory
        self.persona_limit = persona_limit
        self.checkpoint_every, self.max_attempts = checkpoint_every, max_attempts
        self.minimum_dev_successes = minimum_dev_successes
        self.load_inputs = input_loader or exp.load_inputs
        self.dev = self.test = self.selection = None
        self.environment_runs = set()

    def stage(self, split, pairs, personas, spec, selection=None):
        protocol = exp.make_protocol(self.base, pairs, personas, spec, split, self.generation)
        protocol["inference_sha256"] = exp.file_hash(self.base / "colab_inference.py")
        if selection is not None:
            # Isolate tests chosen by a different development experiment or rule.
            protocol["selection_sha256"] = exp.digest(selection)
        run_dir, run_id = exp.prepare_run(self.local_root, protocol)
        store = self.store_factory([*self.drive_relative, "runs", split, run_id[:20]])
        store.ensure_manifest(run_dir / "manifest.json")
        store.restore(run_dir)
        tasks = exp.tasks_for(pairs, personas)
        records = exp.read_records(run_dir, run_id, tasks)
        exp.index_records(records)
        store.publish_pending(run_dir)
        store.preflight()
        stage = {"split": split, "pairs": pairs, "personas": personas, "tasks": tasks,
                 "run_dir": run_dir, "run_id": run_id, "store": store}
        done = len(exp.index_records(records)[0])
        print(f"{split.upper()}: recovered {done:,}/{len(tasks):,} successes; "
              f"https://drive.google.com/drive/folders/{store.root}")
        return stage

    def records(self, stage):
        return exp.read_records(stage["run_dir"], stage["run_id"], stage["tasks"])

    def complete(self, stage):
        return len(exp.index_records(self.records(stage))[0]) == len(stage["tasks"])

    def snapshot(self, stage):
        # Only export a summary after all local final files have been acknowledged.
        exp.index_records(self.records(stage))
        stage["store"].publish_pending(stage["run_dir"])
        report = exp.summarize_run(stage["run_dir"], stage["run_id"],
                                   stage["pairs"], stage["personas"], stage["tasks"])
        stage["store"].export(stage["run_dir"])
        return report

    def prepare(self):
        pairs, personas, spec = self.load_inputs(self.base, "dev", None, self.persona_limit, True)
        self.dev = self.stage("dev", pairs, personas, spec)
        recovered = len(exp.index_records(self.records(self.dev))[0])
        if recovered < self.minimum_dev_successes:
            raise RuntimeError(f"Expected at least {self.minimum_dev_successes} dev successes; recovered {recovered}. Locate missing results first.")
        if self.complete(self.dev):
            self.prepare_test()
        return self

    def prepare_test(self):
        if self.test is not None:
            return
        report = self.snapshot(self.dev)
        selection = choose_persona(report, self.dev["personas"], self.dev["run_id"])
        # Freeze the selection remotely BEFORE even loading the test data.
        payload = (exp.canonical(selection) + "\n").encode()
        self.dev["store"].put(self.dev["store"].root, "selection.json", payload)
        exp.atomic_json(self.dev["run_dir"] / "selection.json", selection)
        self.selection = selection
        chosen = selection["selected_persona"]
        print(f"Selected {chosen['id']} by complete development accuracy; control remains separate.")
        pairs, available, spec = self.load_inputs(self.base, "test", None, None, True)
        control = next(p for p in available if p["kind"] == "control")
        self.test = self.stage("test", pairs, [chosen, control], spec, selection)
        self.test["store"].put(self.test["store"].root, "selection.json", payload)
        exp.atomic_json(self.test["run_dir"] / "selection.json", selection)

    @property
    def needs_inference(self):
        stage = self.test or self.dev
        return bool(exp.pending_tasks(stage["tasks"], self.records(stage), self.max_attempts))

    def record_environment(self, stage, predictor):
        if stage["run_id"] in self.environment_runs or not hasattr(predictor, "environment"):
            return
        environment = predictor.environment()
        environment.update(storage_version=exp.STORAGE_VERSION, checkpoint_every=self.checkpoint_every,
            runner_sha256=exp.file_hash(self.base / "experiment.py"),
            checkpoint_backend_sha256=exp.file_hash(self.base / "drive_checkpoints.py"),
            workflow_sha256=exp.file_hash(self.base / "overnight.py"))
        path = stage["run_dir"] / "environments" / f"{uuid.uuid4().hex}.json"
        exp.atomic_json(path, environment)
        stage["store"].environment(path)
        self.environment_runs.add(stage["run_id"])

    def finish_stage(self, stage, predictor, remaining_budget):
        while not self.complete(stage):
            before = self.records(stage)
            pending = exp.pending_tasks(stage["tasks"], before, self.max_attempts)
            if not pending:
                self.snapshot(stage)
                raise RuntimeError(f"{stage['split']} is incomplete and retries are exhausted. No selection/test advancement; inspect errors before raising MAX_ATTEMPTS.")
            if remaining_budget == 0:
                self.snapshot(stage)
                return False, 0
            if predictor is None:
                raise RuntimeError("Load the GPU model before continuing inference")
            if getattr(predictor, "settings", self.generation) != self.generation:
                raise ValueError("Predictor generation settings differ from the workflow")
            self.record_environment(stage, predictor)
            try:
                after = exp.run_tasks(stage["run_dir"], stage["run_id"], stage["tasks"], predictor,
                    remaining_budget, self.max_attempts, self.checkpoint_every, stage["store"].publish)
            except BaseException:
                try:
                    self.snapshot(stage)
                except Exception as export_error:
                    print(f"Partial summary export also failed: {export_error}. Closed checkpoints remain the source of truth.")
                raise
            if remaining_budget is not None:
                remaining_budget -= len(after) - len(before)
            # Parse errors are retried automatically, within the persistent attempt limit.
        self.snapshot(stage)
        return True, remaining_budget

    def run(self, predictor, max_new_calls=None):
        if max_new_calls is not None and (type(max_new_calls) is not int or max_new_calls < 1):
            raise ValueError("max_new_calls must be None or a positive integer")
        done, budget = self.finish_stage(self.dev, predictor, max_new_calls)
        if not done:
            print("Invocation call limit reached during dev. Resume this workflow to continue.")
            return self.export()
        self.prepare_test()
        done, _ = self.finish_stage(self.test, predictor, budget)
        if not done:
            print("Invocation call limit reached during test. Resume this workflow to continue.")
        return self.export()

    def export(self):
        dev_report = self.snapshot(self.dev)
        test_report = self.snapshot(self.test) if self.test else None
        progress = {"updated_at": exp.utcnow(), "selection_rule": SELECTION_RULE,
                    "dev_run_id": self.dev["run_id"], "dev_successful_calls": dev_report["successful_calls"],
                    "dev_expected_calls": dev_report["expected_calls"],
                    "stage": "complete" if test_report and test_report["complete"] else "test" if self.test else "dev",
                    "selected_persona_id": self.selection["selected_persona"]["id"] if self.selection else None,
                    "test_run_id": self.test["run_id"] if self.test else None,
                    "test_successful_calls": test_report["successful_calls"] if test_report else 0,
                    "test_expected_calls": test_report["expected_calls"] if test_report else None,
                    "dev_drive_url": "https://drive.google.com/drive/folders/" + self.dev["store"].root,
                    "test_drive_url": "https://drive.google.com/drive/folders/" + self.test["store"].root if self.test else None}
        exp.atomic_json(self.dev["run_dir"] / "workflow.json", progress)
        self.dev["store"].put(self.dev["store"].root, "workflow.json",
                              (exp.canonical(progress) + "\n").encode(), mutable=True)
        print(f"Workflow stage: {progress['stage']}; dev {progress['dev_successful_calls']}/{progress['dev_expected_calls']}; "
              f"test {progress['test_successful_calls']}/{progress['test_expected_calls']}")
        return progress
