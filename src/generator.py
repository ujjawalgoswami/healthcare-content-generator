from transformers import pipeline
from prompts import get_prompt

# Load GPT-2 model
generator = pipeline(
    "text-generation",
    model="gpt2"
)

def generate_summary(topic):

    prompt = get_prompt().format(topic=topic)

    output = generator(
        prompt,
        max_new_tokens=120,
        temperature=0.6,
        do_sample=True,
        top_p=0.9,
        num_return_sequences=1,
        pad_token_id=50256
    )

    text = output[0]["generated_text"]

    # Remove the prompt part
    result = text.replace(prompt, "")

    return result.strip()