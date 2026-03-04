import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import HomePage from './pages/HomePage';
import ProductsPage from './pages/ProductsPage';
import ProductDetailPage from './pages/ProductDetailPage';
import CartPage from './pages/CartPage';
import OrdersPage from './pages/OrdersPage';
import LoginPage from './pages/LoginPage';
import { getCurrentUser, clearUser } from './utils/auth';
import { loadCart } from './utils/cart';
import './App.css';

function App() {
  const [cartCount, setCartCount] = useState(0);
  const [user, setUser] = useState(getCurrentUser());

  useEffect(() => {
    const updateCartCount = () => {
      const items = loadCart();
      setCartCount(items.length);
    };
    updateCartCount();
    const interval = setInterval(updateCartCount, 1000);
    window.addEventListener('focus', updateCartCount);
    return () => {
      clearInterval(interval);
      window.removeEventListener('focus', updateCartCount);
    };
  }, []);

  const handleLogout = () => {
    clearUser();
    setUser(null);
  };

  return (
    <Router>
      <nav className="navbar navbar-expand-lg navbar-dark" style={{backgroundColor: '#2c3e50'}}>
        <div className="container">
          <Link className="navbar-brand fw-bold" to="/" style={{fontSize: '1.5rem'}}>
            🚜 Harvester & Tractor Shop
          </Link>
          <button className="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
            <span className="navbar-toggler-icon"></span>
          </button>
          <div className="collapse navbar-collapse" id="navbarNav">
            <ul className="navbar-nav ms-auto">
              <li className="nav-item">
                <Link className="nav-link" to="/">Home</Link>
              </li>
              <li className="nav-item">
                <Link className="nav-link" to="/products">Products</Link>
              </li>
              <li className="nav-item">
                <Link className="nav-link position-relative" to="/cart">
                  Cart
                  {cartCount > 0 && (
                    <span className="position-absolute top-0 start-100 translate-middle badge rounded-pill bg-danger">
                      {cartCount}
                    </span>
                  )}
                </Link>
              </li>
              <li className="nav-item">
                <Link className="nav-link" to="/orders">Orders</Link>
              </li>
              <li className="nav-item">
                {user ? (
                  <span>
                    <span className="nav-link">{user.username}</span>
                    <Link className="nav-link" to="/" onClick={handleLogout}>Logout</Link>
                  </span>
                ) : (
                  <Link className="nav-link" to="/login">Login</Link>
                )}
              </li>
            </ul>
          </div>
        </div>
      </nav>

      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/products" element={<ProductsPage />} />
        <Route path="/products/:id" element={<ProductDetailPage />} />
        <Route path="/cart" element={<CartPage />} />
        <Route path="/orders" element={<OrdersPage />} />
        <Route path="/login" element={<LoginPage />} />
      </Routes>

      <footer className="bg-dark text-white text-center py-4 mt-5">
        <div className="container">
          <p>&copy; 2026 Harvester & Tractor Shop. All rights reserved.</p>
        </div>
      </footer>
    </Router>
  );
}

export default App;
