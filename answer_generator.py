from openai import OpenAI


client = OpenAI()



SYSTEM_PROMPT = """
You are a senior data analyst.

Your job is to explain analysis results to business users.

Rules:
- Never invent values or conclusions.
- Only use the supplied analysis result.
- Keep answers concise.
- Explain the analysis result clearly.

"""


def generate_answer(user_request, execution_plan, analysis_result):
    """Converts the technical analysis result into a natural-language answer"""

    prompt = f"""
You are an AI Data Analyst.

The user asked:
{user_request}

The analysis plan was:
{execution_plan}

The analysis result was:
{analysis_result}

Explain the result clearly and naturally.

Rules:
- Answer the user's original question directly.
- Base the answer only on the analysis result.
- Do not invent numbers or conclusions.
- Mention important findings.
- Keep the answer concise and easy to understand.
"""

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text