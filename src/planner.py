# The code call for the planning agent

#-- create client
import aisuite as ai
client = ai.Client(
    provider_configs={
        "ollama": {
            "timeout":600
        }
    }
)

def planner(topic: str, model: str) -> str:
    prompt = f"""
    You are the planner agent.

    Your task is to create a list of instructions for the writing agent
    based on the topic: {topic}.

    Do not write the lecture notes yourself.

    Return only a numbered list of instructions for the writing agent.

    The instructions should specify:
    - what mathematical content should be covered,
    - what definitions should be included,
    - An example and a non-examples following definitions, where appropriate,
    - exercise for the student to find their own (another) example and non-example,
    - and how the material should be organized within the page limit.

    Your plan should be such that when the writing agent writes the notes
    it should not exceed five pages.
    """

    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )

    return response.choices[0].message.content.strip()