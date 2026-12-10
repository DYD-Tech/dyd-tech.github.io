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

const languagePicker = document.querySelector('.language-picker');
if (languagePicker) {
  document.addEventListener('click', (event) => {
    if (!languagePicker.contains(event.target)) languagePicker.open = false;
  });

  languagePicker.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && languagePicker.open) {
      languagePicker.open = false;
      languagePicker.querySelector('summary').focus();
    }
  });

  languagePicker.addEventListener('focusout', (event) => {
    if (event.relatedTarget && !languagePicker.contains(event.relatedTarget)) {
      languagePicker.open = false;
    }
  });
}
