from datetime import datetime, timezone

def format_products(shopping_results):
    formatted_list = []
    
    for product in shopping_results:
        formatted_product = {
            "title" : product.get("title"),
            "source": product.get("source"),
            "price": product.get("extracted_price"),
            "og_price": product.get("extracted_old_price"),
            "product_link": product.get("product_link")
        }
        
        formatted_list.append(formatted_product)
        
    return {
        "last_checked": datetime.now(timezone.utc).isoformat(),
        "currency": "SAR",
        "results": formatted_list
    }
    
# test
