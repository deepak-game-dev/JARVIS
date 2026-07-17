from dotenv import load_dotenv

from services.research_service import ResearchService

load_dotenv()

research = ResearchService()

result = research.research(

    "Who is the CEO of NVIDIA?"

)

print(result["summary"])

print("\nSources:\n")

for source in result["sources"]:

    print(source["title"])

    print(source["url"])

    print()