import torch
from datasets import load_dataset
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from peft import LoraConfig
from trl import SFTConfig, SFTTrainer, DPOConfig, DPOTrainer

# base hugging face pretrained model
model_id = "Qwen/Qwen2.5-0.5B-Instruct"

# quantization for model compression
quant_config = BitsAndBytesConfig(
    load_in_4bit=True,                     # reduces memory footprint by 4x
    bnb_4bit_compute_dtype=torch.bfloat16, # COMPUTATIONS are done in 16-bit floats
    bnb_4bit_quant_type="nf4",             # "normal float 4" or weight distribution
    bnb_4bit_use_double_quant=True             # Quantizes the quantization constants <- saves a little more ram
)

# loading tokenizer and model
tokenizer = AutoTokenizer.from_pretrained(model_id)
tokenizer.pad_token = tokenizer.eos_token # eos used as filler

model = AutoModelForCausalLM.from_pretrained(
    model_id,
    quantization_config=quant_config,
    device_map="auto" # detects GPU and loads as much of the model as possible on it
)

# LoRA configuration
peft_config = LoraConfig(
    r=16,
    lora_alpha=32,
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM",
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj"]
)

# Supervised Fine-Tuning
sft_dataset = load_dataset("json", data_files="synthetic_sft_data.json", split="train")

sft_config = SFTConfig(
    output_dir="./llmenura-sft",
    learning_rate=2e-4,
    per_device_train_batch_size=2,
    gradient_accumulation_steps=4,
    max_seq_length=1024,
    packing=False,
    dataset_text_field="text"
)

# The trainer
sft_trainer = SFTTrainer(
    model=model,
    args=sft_config,
    train_dataset=sft_dataset,
    peft_config=peft_config,
    processing_class=tokenizer
)

sft_trainer.train()
sft_trainer.model.save_pretrained("./llmenura-sft-adapter")

# DPO (output ranking stage)
dpo_dataset = load_dataset("json", data_files="preference_dpo_data.json", split="train")

dpo_config = DPOConfig(
    output_dir="./llmenura-dpo",
    learning_rate=5e-5,
    per_device_train_batch_size=2,
    gradient_accumulation_steps=4,
    beta=0.1
)

dpo_trainer = DPOTrainer(
    model=model,
    args=dpo_config,
    train_dataset=dpo_dataset,
    processing_class=tokenizer
)

dpo_trainer.train()
dpo_trainer.model.save_pretrained("./llmenura-final-adapter")