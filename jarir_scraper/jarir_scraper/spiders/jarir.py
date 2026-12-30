import scrapy


class JarirSpider(scrapy.Spider):
    name = "jarir"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        product_url = kwargs.get("product_url")
        if not product_url:
            raise ValueError("Please provide a product URL using -a product_url=...")
        
        self.start_urls = [product_url]
    
    
    def parse(self, response):

        title = response.css(".product-title__title").xpath("string(.)").get()

        if title:
            title = title.strip().rstrip(",")
        else:
            title = None
        price_text = (
            response.css(".j-price-box__current .price_alignment")
            .xpath("string(.)")
            .get()
        )

        if price_text:
            current_price = int(price_text.strip().replace(",", ""))
        else:
            current_price = None

        yield {
            "title": title,
            "current_price": current_price,
            "currency": "SAR",
            "source": "Jarir",
            "product_link": response.url,
        }
