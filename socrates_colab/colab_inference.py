"""GPU backend; imported only in Colab's model-loading cell."""
import importlib.metadata
import platform
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, set_seed
from experiment import MODEL_ID, MODEL_REVISION, utcnow


class SocratesPredictor:
    def __init__(self, generation):
        if not torch.cuda.is_available():
            raise RuntimeError("Select Runtime > Change runtime type > GPU, then reconnect.")
        if generation.get("do_sample") is not False:
            raise ValueError("This protocol uses greedy decoding; stochastic sampling requires a new protocol.")
        self.settings = dict(generation)
        set_seed(generation["seed"])
        quantization = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                                         bnb_4bit_use_double_quant=True, bnb_4bit_compute_dtype=torch.float16)
        print(f"Loading pinned revision {MODEL_REVISION}. First download is about 30 GB, even with 4-bit loading.")
        self.tokenizer = AutoTokenizer.from_pretrained(MODEL_ID, revision=MODEL_REVISION, trust_remote_code=False)
        self.model = AutoModelForCausalLM.from_pretrained(
            MODEL_ID, revision=MODEL_REVISION, quantization_config=quantization,
            device_map={"": 0}, dtype=torch.float16, low_cpu_mem_usage=True,
            attn_implementation="sdpa", trust_remote_code=False, use_safetensors=True)
        self.model.eval()
        if self.tokenizer.pad_token_id is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token
        print(f"Model memory footprint: {self.model.get_memory_footprint()/1024**3:.2f} GiB")

    def __call__(self, messages):
        encoded = self.tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True,
                                                     return_tensors="pt", return_dict=True)
        n_input = encoded["input_ids"].shape[1]
        if n_input > self.settings["max_input_tokens"]:
            raise ValueError(f"Prompt has {n_input} tokens, above the limit. No silent truncation; shorten profiles or create a new configuration.")
        encoded = {k: v.to("cuda:0") for k, v in encoded.items()}
        with torch.inference_mode():
            output = self.model.generate(**encoded, do_sample=False,
                                         max_new_tokens=self.settings["max_new_tokens"],
                                         pad_token_id=self.tokenizer.pad_token_id,
                                         eos_token_id=self.tokenizer.eos_token_id, use_cache=True)
        tokens = output[0, n_input:]
        raw = self.tokenizer.decode(tokens, skip_special_tokens=True).strip()
        return {"raw_output": raw, "input_tokens": n_input, "output_tokens": len(tokens)}

    def environment(self):
        return {"recorded_at": utcnow(), "python": platform.python_version(), "torch": torch.__version__,
                "cuda": torch.version.cuda, "gpu": torch.cuda.get_device_name(0),
                "gpu_memory_GiB": torch.cuda.get_device_properties(0).total_memory/1024**3,
                "model_revision": MODEL_REVISION,
                "packages": {p: importlib.metadata.version(p) for p in
                             ["transformers", "accelerate", "bitsandbytes", "huggingface-hub", "safetensors"]}}
