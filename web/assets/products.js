const products = document.querySelector('.products');
const trigger = products.querySelector('summary');

document.addEventListener('click', (event) => {
  if (!products.contains(event.target) || event.target.closest('.products-panel a')) {
    products.open = false;
  }
});

document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && products.open) {
    products.open = false;
    trigger.focus();
  }
});

products.addEventListener('focusout', (event) => {
  if (event.relatedTarget && !products.contains(event.relatedTarget)) {
    products.open = false;
  }
});
