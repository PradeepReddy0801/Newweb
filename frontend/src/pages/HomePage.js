import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { productAPI } from '../api/client';

function HomePage() {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchProducts = async () => {
      try {
        const response = await productAPI.getFeatured();
        setProducts(response.data);
      } catch (error) {
        console.error('Error fetching products:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchProducts();
  }, []);

  if (loading) return <div className="text-center p-5">Loading...</div>;

  return (
    <div>
      <div className="" style={{background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)', color: 'white', padding: '60px 0', marginBottom: '40px', textAlign: 'center'}}>
        <div className="container">
          <h1 className="mb-3" style={{fontSize: '3rem', fontWeight: 'bold', fontFamily: 'Georgia, serif'}}>Welcome Jai Hanuman Harvester & Tractor Shop</h1>
          <p style={{fontSize: '1.2rem', fontStyle: 'italic'}}>Premium agricultural equipment, parts, and supplies</p>
        </div>
      </div>

      <div className="container py-5">
        <h2 className="mb-4" style={{fontFamily: 'Georgia, serif', color: '#2c3e50'}}>Featured Products</h2>
        <div className="row">
          {products.map((product) => (
            <div key={product.id} className="col-md-6 col-lg-4 mb-4">
              <div className="card h-100" style={{borderRadius: '10px', boxShadow: '0 4px 8px rgba(0,0,0,0.1)', border: 'none', transition: 'transform 0.3s, box-shadow 0.3s', cursor: 'pointer'}} onMouseEnter={(e) => {e.currentTarget.style.transform = 'translateY(-5px)'; e.currentTarget.style.boxShadow = '0 8px 16px rgba(0,0,0,0.2)';}} onMouseLeave={(e) => {e.currentTarget.style.transform = 'translateY(0)'; e.currentTarget.style.boxShadow = '0 4px 8px rgba(0,0,0,0.1)';}}>
                <img
                  src={product.image}
                  className="card-img-top"
                  alt={product.name}
                  style={{height: '200px', objectFit: 'cover', borderTopLeftRadius: '10px', borderTopRightRadius: '10px'}}
                  onError={(e) => { e.target.onerror = null; e.target.src = 'data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300"><rect width="100%" height="100%" fill="%23efefef"/><text x="50%" y="50%" dominant-baseline="middle" text-anchor="middle" fill="%23999" font-size="20">Loading...</text></svg>'; }}
                />
                <div className="card-body">
                  <h5 className="card-title" style={{fontFamily: 'Arial, sans-serif', fontWeight: 'bold', color: '#2c3e50'}}>{product.name}</h5>
                  <p className="card-text text-muted small" style={{fontStyle: 'italic'}}>{product.brand}</p>
                  <p className="card-text" style={{fontWeight: 'bold', color: '#e74c3c', fontSize: '1.3rem'}}>${parseFloat(product.price).toFixed(2)}</p>
                  <p className="card-text small text-truncate">{product.description.substring(0, 80)}...</p>
                </div>
                <div className="card-footer" style={{borderTop: 'none', backgroundColor: '#f8f9fa', borderBottomLeftRadius: '10px', borderBottomRightRadius: '10px'}}>
                  <Link className="btn btn-primary w-100" to={`/products/${product.id}`} style={{backgroundColor: '#667eea', border: 'none', fontWeight: 'bold'}}>View Details</Link>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

export default HomePage;
