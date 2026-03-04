import React, { useEffect, useState } from 'react';
import { orderAPI } from '../api/client';
import { getCurrentUser } from '../utils/auth';

const GUEST_ORDERS_KEY = 'harvester_guest_orders';

function loadGuestOrders() {
  try {
    const raw = localStorage.getItem(GUEST_ORDERS_KEY);
    return raw ? JSON.parse(raw) : [];
  } catch (e) {
    return [];
  }
}

function OrdersPage() {
  const [orders, setOrders] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetch = async () => {
      setLoading(true);
      const user = getCurrentUser();
      let combined = [];
      if (user) {
        try {
          const res = await orderAPI.getAll();
          combined = res.data;
        } catch (err) {
          console.error('Error fetching server orders', err);
        }
      }

      // always append guest local orders
      const guest = loadGuestOrders();
      combined = (Array.isArray(combined) ? combined : []).concat(guest.reverse());
      setOrders(combined);
      setLoading(false);
    }
    fetch();
  }, []);

  if (loading) return <div className="text-center p-5">Loading orders...</div>;

  return (
    <div className="container py-5">
      <h1 className="mb-4" style={{fontFamily: 'Georgia, serif', color: '#2c3e50'}}>Your Orders</h1>
      {orders.length === 0 ? (
        <div className="alert alert-info" style={{backgroundColor: '#d1ecf1', borderColor: '#bee5eb'}}>
          <h5>No orders yet</h5>
          <p>Start shopping to create your first order!<br/>
          <a href="/products" className="alert-link">View Products</a></p>
        </div>
      ) : (
        <div>
          <p className="text-muted">Showing {orders.length} order(s)</p>
          <div className="list-group">
            {orders.map((o, idx) => (
              <div key={o.id || o.order_number || idx} className="list-group-item" style={{borderRadius: '8px', marginBottom: '10px', boxShadow: '0 2px 4px rgba(0,0,0,0.1)'}}>
                <div className="d-flex justify-content-between align-items-start">
                  <div>
                    <strong style={{fontSize: '1.1rem'}}>Order #{o.order_number || 'N/A'}</strong>
                    <div className="text-muted small mt-2">
                      <div>Status: <span className="badge bg-info">{(o.status || 'pending').toUpperCase()}</span></div>
                      <div className="mt-1">Date: {o.created_at ? new Date(o.created_at).toLocaleDateString() : (o.date ? new Date(o.date).toLocaleDateString() : 'N/A')}</div>
                      {o.name && <div className="mt-1">Customer: {o.name}</div>}
                      {o.address && <div className="mt-1" style={{maxWidth: '300px'}}>Address: {o.address}</div>}
                    </div>
                  </div>
                  <div className="text-end">
                    <div style={{fontSize: '1.3rem', fontWeight: 'bold', color: '#e74c3c'}}>${Number(o.total_amount || 0).toFixed(2)}</div>
                    {o.items && o.items.length > 0 && <div className="text-muted small mt-2">Items: {o.items.length}</div>}
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}

export default OrdersPage;
