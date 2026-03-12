def get_prompt():

    prompt = """
You are a medical documentation assistant.

Generate a structured healthcare patient summary.

Topic: {topic}

Write in the following format:

Patient Condition:
Symptoms:
Diagnosis:
Treatment Plan:
Follow-up Recommendations:
"""

    return prompt