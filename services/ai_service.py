import os
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


class AIService:

    def __init__(self):

        self.client = OpenAI(

            base_url="https://openrouter.ai/api/v1",

            api_key=os.getenv("OPENROUTER_API_KEY")

        )

        self.model = "openai/gpt-4.1-mini"

    def chat(self, prompt: str):

        response = self.client.chat.completions.create(

            model=self.model,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]

        )

        return response.choices[0].message.content
    
    def needs_internet(self, query: str) -> bool:

        prompt = f"""
    You are the routing system of JARVIS.

    Determine whether answering the user's question requires
    LIVE or CURRENT information from the internet.

    Reply with ONLY one word:

    YES
    or
    NO

    Question:

    {query}
    """

        response = self.chat(prompt)

        return response.strip().upper().startswith("YES")
    

    def choose_capability(self, goal, capabilities):

        prompt = f"""
    You are JARVIS's decision engine.

    Available capabilities:

    {json.dumps(capabilities, indent=2)}

    User Goal:

    {goal}

    Choose the BEST capability.

    Return ONLY valid JSON.

    Example:

    {{
        "capability":"research",
        "confidence":0.98,
        "reasoning":"The user wants information."
    }}

    If nothing matches:

    {{
        "capability":null,
        "confidence":0.0,
        "reasoning":"No suitable capability."
    }}
    """

        response = self.chat(prompt)

        print("\n========== AI RAW RESPONSE ==========")
        print(response)
        print("=====================================\n")

        # Remove markdown code fences if present
        response = response.strip()

        if response.startswith("```"):
            lines = response.splitlines()

            # Remove first line (```json or ```)
            lines = lines[1:]

            # Remove last line (```)
            if lines and lines[-1].strip() == "```":
                lines = lines[:-1]

            response = "\n".join(lines)

        try:
            return json.loads(response)

        except json.JSONDecodeError as e:

            print("Failed to parse JSON:")
            print(response)

            raise e