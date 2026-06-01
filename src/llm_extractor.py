from dotenv import load_dotenv
import os
import json
from openai import OpenAI

load_dotenv()

oai_key = os.getenv("OAI_KEY")

client = OpenAI(api_key=oai_key)

PROMPT = """
Extract one cause-and-effect relationship from the sentence.

Return ONLY JSON.

If there is a cause-and-effect relationship:

{{
  "cause": "cause phrase",
  "relation": "causal word or phrase",
  "effect": "effect phrase",
  "confidence": 0.0
}}

If there is no cause-and-effect relationship:

{{
  "cause": null,
  "relation": null,
  "effect": null,
  "confidence": 0.0
}}

Sentence:
{sentence}
"""

def extract(sentence):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": PROMPT.format(sentence=sentence)}
        ],
        temperature=0,
        response_format={"type": "json_object"}
    )

    text = response.choices[0].message.content
    print(text)

    try:
        data = json.loads(text)

        for field in ["cause", "relation", "effect", "confidence"]:
            if field not in data:
                return None

        if data["cause"] is None or data["effect"] is None:
            return None

        return data

    except Exception as e:
        print("JSON parse error:", e)
        return None