from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv() # runs the pass_key from .env

client = OpenAI()

def plan(user_request):
 completion = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[ {
        "role": "system",
        "content": """
You are the planner of an AI Data Analyst Agent.

Available skills:
- statistics
- data_quality
- correlation
- filtering
- group_by

Return ONLY a valid JSON object.
{
    "skill":"correlation",
    "column1":"...",
    "column2":"..."
}

Do not explain.
Do not add markdown.
Do not write anything except JSON.
"""
    },
            {
                "role": "user",
                "content": user_request
            }
        ]
    )

 return json.loads(completion.choices[0].message.content)