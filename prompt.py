import json

def build_prompt(input_json_path):

    with open(input_json_path, 'r') as f:
        data = json.load(f)

    # answers about style
    style_profile = ""

    i = 1
    for question, answer in data['questionnaire'].items():
        style_profile += f"{i}. {question}: {answer}\n"
        i = i + 1

    # all messages, documents, emails concatenated
    samples = data['documents'] + data['emails'] + data['messages']

    # mimicry prompt
    prompt = f"""
    You are an expert linguistic profiler. I am fine-tuning a small model to mimic my style.
    
    STYLISTIC PROFILE:
    {style_profile}

    RAW WRITING EXAMPLES:
    {samples}

    GOAL 1 (SFT Data): Generate 20 diverse "User/Assistant" pairs. 
    The "User" asks a random question. The "Assistant" answers exactly in the style shown above.
    Format: {{"text": "<|im_start|>user\\n[Question]<|im_end|>\\n<|im_start|>assistant\\n[My Stylized Response]<|im_end|>"}}

    GOAL 2 (DPO Data): Generate 10 "Prompt/Chosen/Rejected" sets.
    - 'chosen': A response that is 100% my style.
    - 'rejected': A response that is helpful but sounds like a standard, polite AI.
    Format: {{"prompt": "[Question]", "chosen": "[My Style]", "rejected": "[AI Style]"}}

    Provide the output as two distinct code blocks containing the JSON lists.
    """

    return prompt

if __name__ == "__main__":
    print(build_prompt("user_style_data.json"))