import json

from brain.action import Action
from services.ai_service import AIService


class ActionEngine:

    def __init__(self):

        self.ai = AIService()

    def decide(
        self,
        goal,
        capabilities=None,
        memory=None,
        memory_intent=None
    ):

        prompt = f"""
You are the action decision system of JARVIS.

Your job is ONLY to determine what action JARVIS should take
to accomplish the user's goal.

Do NOT answer the user's question.
Do NOT generate explanations.
Do NOT perform the action.

Understand the meaning and intent of the user's request.

Available actions:

1. remember

Use when the user provides or updates information that should
be stored as long-term memory.

2. execute_capability

Use ONLY when accomplishing the user's goal genuinely requires
an external capability.

A capability should NOT be selected merely because the goal
asks for information, explanation, knowledge, or a question.

JARVIS can answer normal factual questions, explanations,
concepts, tutorials, reasoning questions, and general knowledge
directly.

Use a capability when the task requires something beyond a
normal direct response, such as obtaining live/current external
information, performing an external operation, accessing a
specific external system, or using a specialized capability
that is actually necessary to accomplish the goal.

3. respond

Use when JARVIS can answer the user directly without requiring
another capability.
DECISION PRIORITY:

First determine whether JARVIS can accomplish the user's goal
directly.

If the goal can reasonably be answered or handled directly,
choose "respond".

Only choose "execute_capability" when a capability is genuinely
required.

Do not treat the existence of a capability as evidence that it
must be used.

Do not choose a capability simply because the user's goal is
about a technical topic, factual information, education, or
general knowledge.
Available capabilities:

{capabilities}

Relevant existing memory:

{memory}

Memory analysis:

{memory_intent}

User goal:

{goal}

IMPORTANT:

If the Memory analysis says:

"remember": true

then choose:

"remember"

when the user's message contains information that should be
stored or updated.

Do not research information simply because it contains a topic.

For execute_capability, select the most appropriate capability
from the available capabilities.

For respond, do NOT generate the answer. Only decide that a
direct response is appropriate.

Return ONLY valid JSON.

For remember:

{{
    "type": "remember",
    "confidence": 0.98,
    "reasoning": "The user provided information that should be remembered.",
    "capability": null,
    "parameters": {{}}
}}

For execute_capability:

{{
    "type": "execute_capability",
    "confidence": 0.98,
    "reasoning": "The goal requires an available capability.",
    "capability": "research",
    "parameters": {{}}
}}

For respond:

{{
    "type": "respond",
    "confidence": 0.95,
    "reasoning": "The goal can be answered directly.",
    "capability": null,
    "parameters": {{}}
}}
"""

        response = self.ai.chat(prompt)

        response = response.strip()

        if response.startswith("```"):

            lines = response.splitlines()

            lines = lines[1:]

            if lines and lines[-1].strip() == "```":

                lines = lines[:-1]

            response = "\n".join(lines)

        data = json.loads(response)

        return Action(
            type=data["type"],
            confidence=data["confidence"],
            reasoning=data["reasoning"],
            capability=data.get("capability"),
            parameters=data.get("parameters", {})
        )