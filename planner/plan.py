class Plan:

    def __init__(self, goal):

        self.goal = goal

        self.tasks = []

    def add_task(self, task):

        self.tasks.append(task)