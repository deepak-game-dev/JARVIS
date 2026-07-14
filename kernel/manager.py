class ModuleManager:

    def __init__(self):
        self.modules = {}

    def register(self, module):

        self.modules[module.name] = module

    def start_all(self):

        for module in self.modules.values():

            module.start()

    def stop_all(self):

        for module in self.modules.values():

            module.stop()