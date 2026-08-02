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
- quality
- correlation
- filter
- aggregation
- plot

Return ONLY a valid JSON object.
{
    "skill":"correlation",
    "column1":"...",
    "column2":"..."


    Filter:
{
  "skill": "filter",
  "column": "...",
  "operator": ">",
  "value": 100
}

Group By:
{
  "skill": "aggregation",
  "group_column": "category",
  "value_column": "revenue",
  "metric": "sum"
}
Statistics:
{
  "skill": "statistics",
  "column": "revenue"
}

Data Quality:
{
  "skill": "quality"
}

Plot (two features):
{
  "skill": "plot",
  "column1": "revenue",
  "column2": "profit"
}

Plot (single feature - omit column2 entirely):
{
  "skill": "plot",
  "column1": "revenue"
}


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