# The code call for the planningwriting agent

import aisuite as ai
import ollama
from dotenv import load_dotenv

load_dotenv()

#-- create client
client = ai.Client(
    provider_configs={
        "ollama": {
            "timeout":600
        }
    }
)

#--------- web search function

def search_web(query: str):
    return ollama.web_search(query)

#================================================================================#
#                                    writing agent                               #
#================================================================================#
def writer(plan: str, model: str) -> str:
    prompt = f"""
    You are the writing agent, your task is to get plan from the
    planning agent: 
    
    {plan}

    Write short lecture notes by following the plan step-by-step.
    Do not create a different plan. Do not omit any instruction from
    the plan.

    Limit your response to five pages.
    """

    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )

    return response.choices[0].message.content.strip()