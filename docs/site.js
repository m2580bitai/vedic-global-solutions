{
  document.documentElement.classList.add('js');
  const menu = document.getElementById('menu'), nav = document.getElementById('nav');
  menu.addEventListener('click', () => menu.setAttribute('aria-expanded', nav.classList.toggle('open')));

  const form = document.getElementById('enquiry');
  if (form) {
    const to = JSON.parse(form.dataset.to), done = document.getElementById('done'), pick = form.elements.service;
    const want = new URLSearchParams(location.search).get('service');
    if ([...pick.options].some(o => o.value === want)) pick.value = want;
    const add = (tag, text, href) => { const n = document.createElement(tag); n.textContent = text; if (href) n.href = href; done.append(n); };
    form.addEventListener('submit', ev => {
      ev.preventDefault();
      const f = form.elements;
      const text = `Name: ${f.name.value}\nContact: ${f.reach.value}\nService: ${pick.selectedOptions[0].text}\n\n${f.msg.value}`;
      done.textContent = '';
      if (to.whatsapp || to.email) add('p', 'Your message is ready. Choose how to send it:');
      else add('p', "Online enquiries aren't open yet, so this message has not been sent. You can copy it to keep:");
      add('pre', text);
      if (to.whatsapp) add('a', 'Send on WhatsApp', `https://wa.me/${to.whatsapp}?text=${encodeURIComponent(text)}`);
      if (to.email) add('a', 'Send by email', `mailto:${to.email}?subject=${encodeURIComponent('Website enquiry')}&body=${encodeURIComponent(text)}`);
    });
  }
}
