from dotenv import load_dotenv

from services.ai_service import AIService


def main():

    load_dotenv()

    ai = AIService()

    print("=" * 50)
    print("Testing AI Service...")
    print("=" * 50)

    response = ai.chat(
        "Say hello to Chief in one sentence."
    )

    print("\nAI Response:\n")
    print(response)


if __name__ == "__main__":
    main()