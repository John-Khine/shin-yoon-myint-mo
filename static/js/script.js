// Mobile navigation
const toggle = document.querySelector('.nav-toggle');
const links = document.getElementById('nav-links');
toggle.addEventListener('click', () => {
  const open = links.classList.toggle('open');
  toggle.setAttribute('aria-expanded', open);
});
links.querySelectorAll('a').forEach(a =>
  a.addEventListener('click', () => {
    links.classList.remove('open');
    toggle.setAttribute('aria-expanded', 'false');
  })
);

// Portfolio filters
const filters = document.querySelectorAll('.filter');
const works = document.querySelectorAll('.work');
filters.forEach(btn =>
  btn.addEventListener('click', () => {
    filters.forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    const cat = btn.dataset.filter;
    works.forEach(w => w.classList.toggle('hide', cat !== 'all' && w.dataset.cat !== cat));
  })
);

// Scroll reveal
const revealTargets = document.querySelectorAll('.card, .work, .steps li, .section-head, .about > *, .contact-grid > *');
revealTargets.forEach(el => el.classList.add('reveal'));
const io = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  });
}, { threshold: 0.12 });
revealTargets.forEach(el => io.observe(el));

// Contact form (validated here, saved by the Flask server)
const form = document.getElementById('contact-form');
const status = form.querySelector('.form-status');
form.addEventListener('submit', async e => {
  e.preventDefault();
  let valid = true;
  form.querySelectorAll('[required]').forEach(f => {
    const ok = f.type === 'email' ? /^\S+@\S+\.\S+$/.test(f.value) : f.value.trim() !== '';
    f.classList.toggle('invalid', !ok);
    if (!ok) valid = false;
  });
  status.className = 'form-status ' + (valid ? 'ok' : 'err');
  if (!valid) { status.textContent = 'Please fill in all fields correctly.'; return; }

  status.className = 'form-status';
  status.textContent = 'Sending...';
  try {
    const res = await fetch(form.action, { method: 'POST', body: new FormData(form) });
    const data = await res.json();
    status.className = 'form-status ' + (data.ok ? 'ok' : 'err');
    status.textContent = data.message;
    if (data.ok) form.reset();
  } catch (err) {
    status.className = 'form-status err';
    status.textContent = 'Network error. Please try again.';
  }
});
