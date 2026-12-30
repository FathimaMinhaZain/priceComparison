from fastapi import FastAPI
from backend.serpapi_source import search_shopping
from backend.response_formatter import format_products


app = FastAPI()


@app.get("/")
def home():
    return {"message": "Shop Wise API is running"}


@app.get("/search")
def search_product(q: str):
    data = search_shopping(q)
    
    shopping_results = data.get("shopping_results", [])

    formatted_data = format_products(shopping_results)

    return formatted_data
