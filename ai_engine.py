import ollama

MODEL_NAME = "gemma4:e2b"


def analyse_incident_with_ai(incident, findings, actions):

    prompt = f"""
You are a professional HSE incident investigation assistant.

Analyse the following incident information.

INCIDENT DETAILS:
{incident}

5M INVESTIGATION FINDINGS:
{findings}

PROPOSED ACTIONS:
{actions}

Prepare your analysis using these headings:

1. Incident Summary
2. Immediate Causes
3. Possible Root Causes
4. 5M Analysis
5. Evidence Gaps
6. Corrective Action Recommendations
7. Preventive Action Recommendations
8. Investigator Verification Checklist

IMPORTANT:
- Do not invent facts.
- Separate confirmed observations from possible causes.
- Do not declare a root cause proven without evidence.
- Identify missing evidence.
- Make practical HSE recommendations.
- Require human investigator verification.

Keep the report professional and concise.
"""

    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]

    except Exception as error:
        return f"AI analysis failed: {error}"