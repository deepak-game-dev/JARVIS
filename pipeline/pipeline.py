from pipeline.context import PipelineContext


class MissionPipeline:

    def __init__(self, brain, planner, capabilities):

        self.brain = brain
        self.planner = planner
        self.capabilities = capabilities

        self.brain = brain

        self.planner = planner

    def process(self, mission):

        context = PipelineContext(mission)

        context.understanding = (
            self.brain.reasoning
            .understand(mission)
        )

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

        # Execute the selected capability
        if context.decision.capability:

            context.result = self.capabilities.execute(
                context.decision.capability,
                mission=mission
            )

        return context