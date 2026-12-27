import os, json, requests
from pathlib import Path
from dotenv import load_dotenv, dotenv_values

# loading api key
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

if not os.getenv("SERPAPI_API_KEY"):
    raise ValueError("SERPAPI API key not found")

apiKey = os.getenv("SERPAPI_API_KEY")


def search_shopping():
    parameters = {
        "engine": "google_shopping",
        "q": "Fujifilm Instax Mini Evo Black",
        "gl": "sa",
        "hl": "en",
        "api_key": apiKey,
    }

    # get info from api
    response = requests.get(
        "https://serpapi.com/search.json", params=parameters, timeout=30
    )
    response.raise_for_status()

    # convert to json
    data = response.json()

    return data


if __name__ == "__main__":
    received_data = search_shopping()
    print(len(received_data["shopping_results"]))

    # test
    first_product = received_data["shopping_results"][0]

    print(first_product["title"])
    print(first_product["price"])
    print(first_product["source"])
    
    json_file = json_file = BASE_DIR / "backend" / "cache" / "instax.json"
    json_str = json.dumps(received_data, indent=4)
    json_file.write_text(json_str)
