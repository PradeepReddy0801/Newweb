import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { productAPI, categoryAPI } from '../api/client';
import { addToCartItem } from '../utils/cart';

function ProductsPage() {
  const [products, setProducts] = useState([]);
  const [categories, setCategories] = useState([]);
  const [brands, setBrands] = useState([]);
  const [selectedCategory, setSelectedCategory] = useState(null);
  const [selectedBrand, setSelectedBrand] = useState(null);
  const [searchTerm, setSearchTerm] = useState('');
  const [minPrice, setMinPrice] = useState('');
  const [maxPrice, setMaxPrice] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        // request products with optional category filter
        const params = {};
        if (selectedCategory) params.category = selectedCategory;
        if (searchTerm) params.search = searchTerm;

        const [productsRes, categoriesRes] = await Promise.all([
          productAPI.getAll(params),
          categoryAPI.getAll(),
        ]);

        const productsData = productsRes.data && productsRes.data.results ? productsRes.data.results : productsRes.data;
        const categoriesData = categoriesRes.data && categoriesRes.data.results ? categoriesRes.data.results : categoriesRes.data;

        setProducts(Array.isArray(productsData) ? productsData : []);
        setCategories(Array.isArray(categoriesData) ? categoriesData : []);
      } catch (error) {
        console.error('Error fetching data:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, [selectedCategory, searchTerm]);

  const handleSearch = async (e) => {
    setSearchTerm(e.target.value);
    if (e.target.value) {
      try {
        const response = await productAPI.search(e.target.value);
        const data = response.data && response.data.results ? response.data.results : response.data;
        setProducts(Array.isArray(data) ? data : []);
      } catch (error) {
        console.error('Error searching:', error);
      }
    }
  };

  if (loading) return <div className="text-center p-5">Loading...</div>;

  return (
    <div className="container py-5">
      <h1 className="mb-5">Our Products</h1>
      
      <div className="row">
        <div className="col-md-3">
          <h5>Categories</h5>
          <div className="list-group">
            <button
              className={`list-group-item list-group-item-action ${!selectedCategory ? 'active' : ''}`}
              onClick={() => setSelectedCategory(null)}
            >
              All Products
            </button>
            {categories.map((cat) => (
              <button
                key={cat.id}
                className={`list-group-item list-group-item-action ${selectedCategory === cat.id ? 'active' : ''}`}
                onClick={() => setSelectedCategory(cat.id)}
              >
                {cat.name}
              </button>
            ))}
          </div>

          <h5 className="mt-4">Search</h5>
          <input
            type="text"
            className="form-control"
            placeholder="Search products..."
            value={searchTerm}
            onChange={handleSearch}
          />

          <h5 className="mt-4">Price Range</h5>
          <div className="row">
            <div className="col-6">
              <input
                type="number"
                className="form-control"
                placeholder="Min"
                value={minPrice}
                onChange={(e) => setMinPrice(e.target.value)}
              />
            </div>
            <div className="col-6">
              <input
                type="number"
                className="form-control"
                placeholder="Max"
                value={maxPrice}
                onChange={(e) => setMaxPrice(e.target.value)}
              />
            </div>
          </div>

          <h5 className="mt-4">Brand</h5>
          <div className="list-group">
            <button
              className={`list-group-item list-group-item-action ${!selectedBrand ? 'active' : ''}`}
              onClick={() => setSelectedBrand(null)}
            >
              All Brands
            </button>
            {brands.map((brand) => (
              <button
                key={brand}
                className={`list-group-item list-group-item-action ${selectedBrand === brand ? 'active' : ''}`}
                onClick={() => setSelectedBrand(brand)}
              >
                {brand}
              </button>
            ))}
          </div>
        </div>

        <div className="col-md-9">
          <div className="row">
            {products.map((product) => (
              <div key={product.id} className="col-md-6 col-lg-4 mb-4">
                <div className="card h-100">
                  <Link to={`/products/${product.id}`} className="text-decoration-none text-dark">
                    <div>
                      <img
                        src={product.image}
                        className="card-img-top"
                        alt={product.name}
                        style={{ height: '200px', objectFit: 'cover' }}
                        onError={(e) => { e.target.onerror = null; e.target.src = 'data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300"><rect width="100%" height="100%" fill="%23ececec"/><text x="50%" y="50%" dominant-baseline="middle" text-anchor="middle" fill="%23999" font-size="20">No Image</text></svg>'; }}
                      />
                      <div className="card-body">
                        <h5 className="card-title">{product.name}</h5>
                        <p className="card-text text-muted small">{product.brand}</p>
                        <p className="card-text"><strong>${product.price}</strong></p>
                        <p className="card-text"><small className="text-success">Stock: {product.stock}</small></p>
                      </div>
                    </div>
                  </Link>
                  <div className="card-footer">
                    <button
                      className="btn btn-primary w-100"
                      onClick={(e) => {
                        e.preventDefault();
                        e.stopPropagation();
                        addToCartItem(product, 1);
                        alert(`Added ${product.name} to cart`);
                      }}
                    >
                      Add to Cart
                    </button>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

export default ProductsPage;
