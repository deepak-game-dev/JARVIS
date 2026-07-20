from pipeline.context import PipelineContext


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
        memory = self.brain.memory_reasoner.extract(
            mission
        )

        if memory.get("remember"):

            context.new_memories.append(memory)
        # Step 3: Select capability
        available = self.capabilities.select(
            context.understanding
        )

        # Step 4: Decide
        context.decision = (
            self.brain.decision.decide(
                context.understanding,
                available
            )
        )

        # Step 5: Plan
        context.plan = (
            self.planner
            .create_plan_from_decision(
                context.decision
            )
        )

        # Step 6: Execute
        if context.decision.capability:

            context.result = self.capabilities.execute(
                context.decision.capability,
                mission=mission
            )

        # Step 7: Save newly learned memories
        for memory in context.new_memories:

            self.memory.remember(
                memory["category"],
                memory["key"],
                memory["value"]
            )

        return context