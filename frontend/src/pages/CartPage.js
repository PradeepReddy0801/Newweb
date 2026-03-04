import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { productAPI, orderAPI } from '../api/client';

const CART_KEY = 'harvester_cart_v1';

function loadCart() {
  try {
    const raw = localStorage.getItem(CART_KEY);
    return raw ? JSON.parse(raw) : [];
  } catch (e) {
    return [];
  }
}

function saveCart(items) {
  localStorage.setItem(CART_KEY, JSON.stringify(items));
}

function CartPage() {
  const [items, setItems] = useState(loadCart());
  const [name, setName] = useState('');
  const [phone, setPhone] = useState('');
  const [address, setAddress] = useState('');
  const [city, setCity] = useState('');
  const [stateVal, setStateVal] = useState('');
  const [zip, setZip] = useState('');
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  useEffect(() => {
    saveCart(items);
  }, [items]);

  const removeItem = (productId) => {
    setItems(items.filter(i => i.productId !== productId));
  };

  const updateQty = (productId, qty) => {
    setItems(items.map(i => i.productId === productId ? { ...i, quantity: qty } : i));
  };

  const placeOrder = async () => {
    if (!address || !name || !phone) {
      alert('Please provide name, phone and address');
      return;
    }
    setLoading(true);
    try {
      const payload = {
        name,
        phone,
        address,
        city,
        state: stateVal,
        zip_code: zip,
        payment_method: 'cod',
        items: items.map(i => ({ product_id: i.productId, quantity: i.quantity }))
      };

      const res = await fetch((process.env.REACT_APP_API_URL || 'http://localhost:8000/api/shop') + '/guest_checkout/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });

      if (!res.ok) {
        const text = await res.text();
        throw new Error(text || 'Order failed');
      }

      const data = await res.json();
      // persist guest order locally for viewing in Orders page
      try {
        const guestKey = 'harvester_guest_orders';
        const existing = JSON.parse(localStorage.getItem(guestKey) || '[]');
        const stored = existing.concat([{
          order_number: data.order_number,
          total_amount: data.total_amount || total,
          items: items,
          name,
          phone,
          address,
          city,
          state: stateVal,
          zip_code: zip,
          date: new Date().toISOString(),
          status: data.status || 'pending'
        }]);
        localStorage.setItem(guestKey, JSON.stringify(stored));
      } catch (e) {
        console.warn('Failed to persist guest order locally', e);
      }

      // clear cart
      setItems([]);
      localStorage.removeItem(CART_KEY);
      alert('Order placed! Order number: ' + data.order_number);
      navigate('/');
    } catch (err) {
      console.error(err);
      alert('Failed to place order: ' + err.message);
    } finally {
      setLoading(false);
    }
  };

  const total = items.reduce((s, it) => s + (it.price * it.quantity), 0);

  return (
    <div className="container py-5">
      <h1 className="mb-4">Your Cart</h1>
      {items.length === 0 ? (
        <div className="alert alert-info">Your cart is empty.</div>
      ) : (
        <div>
          <div className="list-group mb-4">
            {items.map(it => (
              <div key={it.productId} className="list-group-item">
                <div className="d-flex justify-content-between align-items-center">
                  <div>
                    <strong>{it.name}</strong>
                    <div className="text-muted small">{it.brand}</div>
                  </div>
                  <div style={{width: 180}}>
                    <input type="number" value={it.quantity} min={1} className="form-control mb-2" onChange={(e) => updateQty(it.productId, parseInt(e.target.value || '1'))} />
                    <div className="text-end"><strong>${(it.price * it.quantity).toFixed(2)}</strong></div>
                    <button className="btn btn-link text-danger" onClick={() => removeItem(it.productId)}>Remove</button>
                  </div>
                </div>
              </div>
            ))}
          </div>

          <h4>Total: ${total.toFixed(2)}</h4>

          <h3 className="mt-4">Shipping & Contact</h3>
          <div className="row">
            <div className="col-md-6">
              <div className="mb-2">
                <input className="form-control" placeholder="Full name" value={name} onChange={e => setName(e.target.value)} />
              </div>
              <div className="mb-2">
                <input className="form-control" placeholder="Phone" value={phone} onChange={e => setPhone(e.target.value)} />
              </div>
              <div className="mb-2">
                <input className="form-control" placeholder="City" value={city} onChange={e => setCity(e.target.value)} />
              </div>
              <div className="mb-2">
                <input className="form-control" placeholder="State" value={stateVal} onChange={e => setStateVal(e.target.value)} />
              </div>
              <div className="mb-2">
                <input className="form-control" placeholder="ZIP" value={zip} onChange={e => setZip(e.target.value)} />
              </div>
            </div>
            <div className="col-md-6">
              <textarea className="form-control" placeholder="Full shipping address" value={address} onChange={e => setAddress(e.target.value)} style={{height: 200}} />
            </div>
          </div>

          <div className="mt-4">
            <button className="btn btn-success" onClick={placeOrder} disabled={loading}>{loading ? 'Placing order...' : 'Place Order (Cash on Delivery)'}</button>
          </div>
        </div>
      )}
    </div>
  );
}

export default CartPage;
