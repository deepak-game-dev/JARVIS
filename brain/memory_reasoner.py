import json


class MemoryReasoner:

    def __init__(self, ai):

        self.ai = ai

    def extract(self, mission):

        prompt = f"""
You are JARVIS's memory system.

Determine whether the user's message contains a long-term fact that should be remembered.

If YES, return JSON:

{{
    "remember": true,
    "category": "...",
    "key": "...",
    "value": "..."
}}

If NO, return:

{{
    "remember": false
}}

User message:

{mission.goal}
"""

        response = self.ai.chat(prompt)

        response = (
            response
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        return json.loads(response)