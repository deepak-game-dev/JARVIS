from pipeline.context import PipelineContext
from pipeline.result import ExecutionResult


class MissionPipeline:

    def __init__(self, brain, planner, capabilities, memory):

        self.brain = brain

        self.planner = planner

        self.capabilities = capabilities

        self.memory = memory

    def process(self, mission):

        context = PipelineContext(mission)

        # Step 1: Recall memories
        context.memories = self.memory.all()

        # Step 2: Understand
        context.understanding = (
            self.brain.reasoning
            .understand(mission)
        )

        # Step 3: Analyze memory intent
        memory = self.brain.memory_reasoner.extract(
            mission
        )

        if memory.get("remember"):

            context.new_memories.append(memory)

        # Step 4: Decide what action JARVIS should take
        context.action = self.brain.action.decide(
            goal=context.understanding.goal.description,
            capabilities=self.capabilities.select(
                context.understanding
            ),
            memory=context.memories,
            memory_intent=memory
        )

        
        memory = self.brain.memory_reasoner.extract(
            mission
        )

        if memory.get("remember"):

            context.new_memories.append(memory)
        # Step 5: Execute the selected action

        if context.action.type == "remember":

            context.result = ExecutionResult(
                success=True,
                action="remember",
                message="Memory stored."
            )

        elif context.action.type == "execute_capability":

            available = self.capabilities.select(
                context.understanding
            )

            context.decision = (
                self.brain.decision.decide(
                    context.understanding,
                    available
                )
            )

            context.plan = (
                self.planner
                .create_plan_from_decision(
                    context.decision
                )
            )

            if context.decision.capability:

                result = self.capabilities.execute(
                    context.decision.capability,
                    mission=mission
                )

                context.result = ExecutionResult(
                    success=result.get("success", False),
                    action="execute_capability",
                    message=result.get("summary", result.get("message", "")),
                    data=result,
                    sources=result.get("sources", [])
                )

        elif context.action.type == "respond":

            response = self.brain.ai.chat(
                context.understanding.goal.description
            )

            context.result = ExecutionResult(
                success=True,
                action="respond",
                message=response
            )

        # Step 7: Save newly learned memories
        for memory in context.new_memories:

            self.memory.remember(
                memory["category"],
                memory["key"],
                memory["value"]
            )

        return context