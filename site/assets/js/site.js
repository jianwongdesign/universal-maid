// United Channel revamp: shared behaviour for every page.
{
  // mobile menu
  const btn = document.getElementById('menuBtn'), nav = document.getElementById('mainNav');
  if (btn && nav) {
    btn.addEventListener('click', () => { const o = nav.classList.toggle('open'); btn.setAttribute('aria-expanded', String(o)); });
    nav.addEventListener('click', e => { if (e.target.closest('a')) { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); } });
    addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); btn.focus(); } });
  }
  // preview forms: never send, just confirm
  document.querySelectorAll('.demo-form').forEach(f => f.addEventListener('submit', e => {
    e.preventDefault();
    const note = f.querySelector('.form-note');
    if (note) { note.textContent = 'Thanks! This is a preview, so nothing was sent. Please call 6344 8807 or WhatsApp 9230 0333.'; note.classList.add('on'); }
  }));
}
