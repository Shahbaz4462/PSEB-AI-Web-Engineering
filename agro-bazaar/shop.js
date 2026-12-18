// Muhammad Shahbaz | IUB SE 4M | PSEB AI Web Engineering
function getCart() {
  return JSON.parse(localStorage.getItem('agrobazaar-cart') || '[]');
}
function saveCart(cart) {
  localStorage.setItem('agrobazaar-cart', JSON.stringify(cart));
  updateCartCount();
}
function updateCartCount() {
  const el = document.getElementById('cart-count');
  if (el) el.textContent = getCart().reduce((sum, item) => sum + item.qty, 0);
}
function addToCart(id) {
  const cart = getCart();
  const found = cart.find(item => item.id === id);
  if (found) found.qty += 1;
  else cart.push({ id: id, qty: 1 });
  saveCart(cart);
  alert('Added to cart');
}
function changeQty(id, delta) {
  let cart = getCart();
  const item = cart.find(i => i.id === id);
  if (item) item.qty += delta;
  cart = cart.filter(i => i.qty > 0);
  saveCart(cart);
  renderCart();
}
function cartTotal() {
  return getCart().reduce((sum, item) => {
    const product = PRODUCTS.find(p => p.id === item.id);
    return sum + (product ? product.price * item.qty : 0);
  }, 0);
}
function renderProducts(container, items) {
  container.innerHTML = items.map(p => `
    <article class="card">
      <div class="thumb">${p.emoji}</div>
      <h3>${p.name}</h3>
      <p>${p.desc}</p>
      <p class="price">Rs ${p.price.toLocaleString()}</p>
      <button class="btn" onclick="addToCart(${p.id})">Add to cart</button>
    </article>`).join('');
}
function renderCart() {
  const box = document.getElementById('cart-items');
  const cart = getCart();
  if (!cart.length) {
    box.innerHTML = '<p>Your cart is empty.</p>';
  } else {
    box.innerHTML = cart.map(item => {
      const p = PRODUCTS.find(x => x.id === item.id);
      return `<div class="row">
        <span>${p.emoji} ${p.name}</span>
        <span>
          <button onclick="changeQty(${p.id}, -1)">−</button>
          ${item.qty}
          <button onclick="changeQty(${p.id}, 1)">+</button>
        </span>
        <strong>Rs ${(p.price * item.qty).toLocaleString()}</strong>
      </div>`;
    }).join('');
  }
  document.getElementById('cart-total').textContent =
    'Total: Rs ' + cartTotal().toLocaleString();
}
updateCartCount();
