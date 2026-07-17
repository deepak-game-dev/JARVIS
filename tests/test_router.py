from dotenv import load_dotenv

from services.research_service import ResearchService

load_dotenv()

research = ResearchService()

questions = [

    "Explain C++ pointers.",

    "What happened in AI today?",

    "Who invented Python?",

    "Latest NVIDIA stock price",

    "Explain polymorphism."

]

for q in questions:

    print("=" * 60)

    print("Question:", q)

    result = research.research(q)

    print("Mode:", result["mode"])

    print()