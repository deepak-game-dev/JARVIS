from jarvis.jarvis import Jarvis
from dotenv import load_dotenv

load_dotenv()

def main():

    jarvis = Jarvis()

    jarvis.start()


if __name__ == "__main__":

    main()