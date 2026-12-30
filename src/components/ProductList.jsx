import products from '../data/products.js'
import { ProductCard } from './ProductCard.jsx'

export function ProductList(props) {

    if (!products || products.length === 0) {
        return <div>No products available</div>
    }

    return (
        <div className="product-list">
            {products.map(
                (product) => {
                    return <ProductCard
                        key={product.id}
                        title={product.title}
                        source={product.source}
                        price={product.price}
                        og_price={product.og_price}
                        product_link={product.product_link}
                    />
                }
            )}
        </div>
    )
}
