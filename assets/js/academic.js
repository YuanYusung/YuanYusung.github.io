// All research text, figures and links are present in the initial HTML.
(() => {
  const root = document.documentElement;
  // The original masthead and Follow menu work with local files as well as Pages.
  const nav = document.querySelector('#site-nav');
  const toggle = nav.querySelector('button');
  const visible = nav.querySelector('.visible-links');
  const menu = nav.querySelector('.hidden-links');
  const links = [...visible.querySelectorAll('li:not(.persist)')];
  const firstControl = visible.querySelector('#theme-toggle');
  const narrow = matchMedia('(max-width: 960px)');
  const follow = document.querySelector('.author__urls-wrapper button');
  function setMenu(open) {
    menu.classList.toggle('hidden', !open);
    toggle.classList.toggle('close', open);
    toggle.setAttribute('aria-expanded', String(open));
  }
  function resize() {
    setMenu(false);
    for (const link of links) {
      if (narrow.matches) menu.append(link);
      else visible.insertBefore(link, firstControl);
    }
  }
  function setFollow(open) {
    follow?.classList.toggle('open', open);
    follow?.setAttribute('aria-expanded', String(open));
  }
  root.classList.replace('no-js', 'js');
  resize();
  setFollow(false);
  narrow.addEventListener('change', resize);
  toggle.onclick = () => setMenu(menu.classList.contains('hidden'));
  if (follow) follow.onclick = () => setFollow(!follow.classList.contains('open'));
  document.addEventListener('click', event => {
    if (!nav.contains(event.target)) setMenu(false);
    if (!follow?.parentElement.contains(event.target)) setFollow(false);
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape') {
      if (!menu.classList.contains('hidden')) toggle.focus();
      if (follow?.classList.contains('open')) follow.focus();
      setMenu(false);
      setFollow(false);
    }
  });

  const copy = document.querySelector('#copy-bib');
  if (copy && navigator.clipboard) {
    const label = copy.textContent;
    copy.hidden = false;
    copy.onclick = async () => {
      const bib = document.querySelector('#bibtex');
      try {
        await navigator.clipboard.writeText(bib.textContent);
        copy.textContent = 'Copied';
      } catch (e) {
        window.getSelection().selectAllChildren(bib);
        copy.textContent = 'Copy selected text';
      }
      setTimeout(() => { copy.textContent = label; }, 2400);
    };
  }
})();
