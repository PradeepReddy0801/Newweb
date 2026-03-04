import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api/shop';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add auth token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const productAPI = {
  getAll: (params) => api.get('/products/', { params }),
  getById: (id) => api.get(`/products/${id}/`),
  search: (query) => api.get('/products/', { params: { search: query } }),
  getFeatured: () => api.get('/products/featured/'),
};

export const categoryAPI = {
  getAll: () => api.get('/categories/'),
};

export const cartAPI = {
  getCart: () => api.get('/cart/'),
  addItem: (productId, quantity) => api.post('/cart/add_item/', { product_id: productId, quantity }),
  removeItem: (cartItemId) => api.post('/cart/remove_item/', { cart_item_id: cartItemId }),
  updateItem: (cartItemId, quantity) => api.post('/cart/update_item/', { cart_item_id: cartItemId, quantity }),
  clear: () => api.post('/cart/clear/'),
};

export const orderAPI = {
  getAll: () => api.get('/orders/'),
  getById: (id) => api.get(`/orders/${id}/`),
  createFromCart: (shippingData) => api.post('/orders/create_from_cart/', shippingData),
  guestCheckout: (payload) => api.post('/guest_checkout/', payload),
};
