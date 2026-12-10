"""Verify the committed completed run without changing its artifacts or using a GPU."""
from pathlib import Path
import csv
import hashlib
import json
import math
import shutil
import sys
import tempfile

PACKAGE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACKAGE))
import experiment as exp
from overnight import choose_persona

ARCHIVE = Path(__file__).resolve().parent / '2026-12-08'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def audit():
    reports, predictions, manifests, selections = {}, {}, {}, {}
    total_records = 0
    for split in ('dev', 'test'):
        folder = ARCHIVE / split
        manifest = read_json(folder / 'manifest.json')
        protocol, run_id = manifest['protocol'], manifest['run_id']
        require(exp.digest(protocol) == run_id, f'{split}: manifest fingerprint mismatch')
        pairs, all_personas, spec = exp.load_inputs(PACKAGE, split, None, None, True)
        personas = protocol['personas']
        require(all(p in all_personas for p in personas), f'{split}: unknown persona profile')
        selection = read_json(folder / 'selection.json')
        expected_protocol = exp.make_protocol(PACKAGE, pairs, personas, spec, split, protocol['generation'])
        expected_protocol['inference_sha256'] = exp.file_hash(PACKAGE / 'colab_inference.py')
        if split == 'test':
            expected_protocol['selection_sha256'] = exp.digest(selection)
        require(expected_protocol == protocol, f'{split}: protocol does not match code/data/profile snapshots')

        provenance = read_json(folder / 'provenance.json')
        raw = (folder / 'checkpoints/combined.jsonl').read_bytes()
        require(sha256(raw) == provenance['combined_sha256'], f'{split}: combined checksum mismatch')
        offset = 0
        for chunk in provenance['source_checkpoints']:
            payload = raw[offset:offset + chunk['bytes']]
            require(sha256(payload) == chunk['sha256'], f'{split}: original checkpoint bytes differ: {chunk["path"]}')
            require(len(payload.splitlines()) == chunk['records'], f'{split}: checkpoint record count mismatch')
            offset += chunk['bytes']
        require(offset == len(raw), f'{split}: unexplained checkpoint bytes')
        for item in provenance['original_export_files']:
            require(exp.file_hash(folder / item['path']) == item['sha256'], f'{split}: changed original export: {item["path"]}')

        tasks = exp.tasks_for(pairs, personas)
        records = exp.read_records(folder, run_id, tasks)
        successes, attempts = exp.index_records(records)
        require(len(records) == len(successes) == len(tasks), f'{split}: missing or duplicate predictions')
        require(all(r['status'] == 'ok' for r in records), f'{split}: failed prediction')
        total_records += len(records)

        # Rebuild summaries in a temporary directory, never overwrite the archive.
        with tempfile.TemporaryDirectory(prefix='socrates_result_audit_') as temporary:
            target = Path(temporary)
            (target / 'checkpoints').mkdir()
            shutil.copyfile(folder / 'checkpoints/combined.jsonl', target / 'checkpoints/combined.jsonl')
            rebuilt = exp.summarize_run(target, run_id, pairs, personas, tasks)
            original = read_json(folder / 'summary.json')
            require({k:v for k,v in rebuilt.items() if k != 'updated_at'} ==
                    {k:v for k,v in original.items() if k != 'updated_at'}, f'{split}: summary JSON differs from raw predictions')
            for name in ('summary.csv', 'pair_predictions.csv'):
                with (target / name).open(encoding='utf-8', newline='') as handle:
                    actual = list(csv.DictReader(handle))
                with (folder / name).open(encoding='utf-8', newline='') as handle:
                    expected = list(csv.DictReader(handle))
                require(actual == expected, f'{split}: {name} differs from raw predictions')
                if name == 'pair_predictions.csv':
                    predictions[split] = expected
        reports[split] = original
        manifests[split] = manifest
        selections[split] = selection
        print(f'{split}: {len(successes):,}/{len(tasks):,} valid unique predictions; '
              f'{len(pairs):,} complete pairs; {len(provenance["source_checkpoints"])} original checkpoints verified')

    selection = choose_persona(reports['dev'], manifests['dev']['protocol']['personas'], manifests['dev']['run_id'])
    require(selection == selections['dev'] == selections['test'], 'Frozen selection differs from complete dev ranking')
    persona = selection['selected_persona']['id']
    require([p['id'] for p in manifests['test']['protocol']['personas']] == [persona, 'control'], 'Wrong test profiles')
    selected = {r['pair_id']: int(r['correct']) for r in predictions['test'] if r['group'] == persona}
    control = {r['pair_id']: int(r['correct']) for r in predictions['test'] if r['group'] == 'control'}
    require(selected.keys() == control.keys(), 'Paired comparison uses different test pairs')
    selected_only = sum(selected[k] and not control[k] for k in selected)
    control_only = sum(control[k] and not selected[k] for k in selected)
    discordant = selected_only + control_only
    p_value = min(1.0, 2 * sum(math.comb(discordant, k) for k in range(min(selected_only, control_only) + 1)) / 2**discordant)
    return {
        'selected_persona_id': persona,
        'verified_total_predictions': total_records,
        'dev_run_id': manifests['dev']['run_id'],
        'test_run_id': manifests['test']['run_id'],
        'test_pairs': len(selected),
        'selected_correct': sum(selected.values()),
        'control_correct': sum(control.values()),
        'selected_accuracy': sum(selected.values()) / len(selected),
        'control_accuracy': sum(control.values()) / len(control),
        'difference_percentage_points': 100 * (sum(selected.values()) - sum(control.values())) / len(selected),
        'paired_counts': {
            'both_correct': sum(selected[k] and control[k] for k in selected),
            'selected_only_correct': selected_only,
            'control_only_correct': control_only,
            'both_wrong': sum(not selected[k] and not control[k] for k in selected),
        },
        'exact_two_sided_mcnemar_p': p_value,
        'comparison_definition': 'Named selected-persona vs control final pair predictions, including the original group-specific hash tie breaks.',
    }


if __name__ == '__main__':
    report = audit()
    require(report == read_json(ARCHIVE / 'comparison.json'), 'Derived comparison differs from committed comparison.json')
    print(json.dumps(report, indent=2))
    print('All completed results and derived comparison verified.')
