from kernel.module import Module


class Brain(Module):

    def __init__(self):

        super().__init__("Brain")

    def start(self):

        print("Brain started.")

    def stop(self):

        print("Brain stopped.")

    def think(self):

        return "Brain operational."