import React, { useState, useEffect } from 'react';
import { productAPI, categoryAPI } from '../api/client';

function ProductsPage() {
  const [products, setProducts] = useState([]);
  const [categories, setCategories] = useState([]);
  const [selectedCategory, setSelectedCategory] = useState(null);
  const [searchTerm, setSearchTerm] = useState('');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [productsRes, categoriesRes] = await Promise.all([
          productAPI.getAll(),
          categoryAPI.getAll(),
        ]);
        setProducts(productsRes.data);
        setCategories(categoriesRes.data);
      } catch (error) {
        console.error('Error fetching data:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  const handleSearch = async (e) => {
    setSearchTerm(e.target.value);
    if (e.target.value) {
      try {
        const response = await productAPI.search(e.target.value);
        setProducts(response.data);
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
        </div>

        <div className="col-md-9">
          <div className="row">
            {products.map((product) => (
              <div key={product.id} className="col-md-6 col-lg-4 mb-4">
                <div className="card h-100">
                  <img src={product.image} className="card-img-top" alt={product.name} style={{height: '200px', objectFit: 'cover'}} />
                  <div className="card-body">
                    <h5 className="card-title">{product.name}</h5>
                    <p className="card-text text-muted small">{product.brand}</p>
                    <p className="card-text"><strong>${product.price}</strong></p>
                    <p className="card-text"><small className="text-success">Stock: {product.stock}</small></p>
                  </div>
                  <div className="card-footer">
                    <button className="btn btn-primary w-100">Add to Cart</button>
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
