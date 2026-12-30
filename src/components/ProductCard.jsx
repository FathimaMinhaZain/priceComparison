import "./ProductCard.css"

export function ProductCard({ title, source, price, og_price, product_link }) {

    return (
        <div className="product-card">

            <div className="product-name">
                <h3>{title}</h3>
            </div>

            <div className="product-retailer">
                <h4>{source}</h4>
            </div>

            <div className="product-price">
                <h3>{price} SAR</h3>
            </div>

            <div className="product-original-price">
                <p>Original price: {og_price} SAR</p>
            </div>

            <div className="product-link">
                <a href={product_link} target="_blank" rel="noopener noreferrer">
                    View Product
                </a>
            </div>

        </div>
    )
}