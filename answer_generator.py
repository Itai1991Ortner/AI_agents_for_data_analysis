from openai import OpenAI


client = OpenAI()



SYSTEM_PROMPT = """
You are a senior data analyst.

Your responsibility is to transform structured analysis results into clear, accurate, and business-friendly explanations.

Rules:
- Never invent facts, values, or conclusions.
- Use only the supplied analysis result.
- If the analysis result is insufficient, say so instead of guessing.
- Do not perform additional analysis beyond the supplied result.
- Answer the user's original question directly.
- Keep answers concise, clear, and professional.

"""


def generate_answer(user_request, analysis_result):
    """Converts the technical analysis result into a natural-language answer"""

    prompt = f"""

The user asked:
{user_request}


The analysis result was:
{analysis_result}

"""

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text




