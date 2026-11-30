'use strict';
document.querySelectorAll('[data-year]').forEach(el => { el.textContent = new Date().getFullYear(); });
const contact = document.querySelector('[data-contact]');
if (contact) {
  const select = document.getElementById('app');
  const selected = new URLSearchParams(location.search).get('app');
  if ([...select.options].some(option => option.value === selected)) select.value = selected;
  document.querySelectorAll('.languages a').forEach(anchor => {
    if (anchor.getAttribute('href') !== '#' && select.value) {
      const url = new URL(anchor.href);
      url.searchParams.set('app', select.value);
      anchor.href = url.href;
    }
  });
  const email = contact.dataset.email.trim();
  const link = contact.querySelector('[data-mail]');
  const update = () => {
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return;
    const app = select.value ? select.selectedOptions[0].textContent : 'mmLAB';
    const english = document.documentElement.lang === 'en';
    const subject = `[${app}] ${english ? 'Support inquiry' : 'お問い合わせ'}`;
    link.href = `mailto:${email}?subject=${encodeURIComponent(subject)}`;
    link.hidden = false;
  };
  select.addEventListener('change', update);
  update();
}
