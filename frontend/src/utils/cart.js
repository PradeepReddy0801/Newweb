const CART_KEY = 'harvester_cart_v1';

export function loadCart() {
  try {
    const raw = localStorage.getItem(CART_KEY);
    return raw ? JSON.parse(raw) : [];
  } catch (e) {
    return [];
  }
}

export function saveCart(items) {
  localStorage.setItem(CART_KEY, JSON.stringify(items));
}

export function addToCartItem(product, quantity = 1) {
  const items = loadCart();
  const existing = items.find(i => i.productId === product.id);
  if (existing) {
    existing.quantity += quantity;
  } else {
    items.push({ productId: product.id, name: product.name, brand: product.brand, price: Number(product.price), quantity });
  }
  saveCart(items);
  return items;
}

export function clearCart() {
  localStorage.removeItem(CART_KEY);
}
