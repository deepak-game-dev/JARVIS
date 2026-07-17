from dotenv import load_dotenv

from services.internet_service import InternetService


load_dotenv()

internet = InternetService()

result = internet.search(

    "Latest NVIDIA AI news"

)

print(result)