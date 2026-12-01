import {contentOrigin,mediaURL,pageURL,pagesBase} from './pages-config.js';

const loader = document.querySelector('[data-live-page]');
const file = location.pathname.slice(pagesBase.pathname.length);
const shell = loader.hasAttribute('data-live-shell');
const slug = file === 'view.html' ? new URLSearchParams(location.search).get('p')
  : (file || 'index').replace(/\.html$/,'');
const scriptFiles = new Set(['inner-nav.js','media-guard.js','logo-3d.js','portfolio.js','film-stage.js','home.js']);

function updateURLs(source) {
  for (const element of source.querySelectorAll('a[href], img[src], video[src], video[poster], source[src]')) {
    for (const attr of ['href','src','poster']) {
      const path = element.getAttribute(attr);
      if (!path) continue;
      const url = path.startsWith('/uploads/') ? mediaURL(path) : pageURL(path);
      element.setAttribute(attr,url);
    }
  }
  const stage = source.querySelector('[data-admin-frames]');
  if (!stage) return;
  stage.dataset.adminFrames = JSON.stringify(JSON.parse(stage.dataset.adminFrames).map(frame=>({
    ...frame, image:mediaURL(frame.image), destination:pageURL(frame.href),
  })));
}

function loadScripts(scripts) {
  for (const source of scripts) {
    const file = new URL(source.getAttribute('src'),pagesBase);
    if (!scriptFiles.has(file.pathname.slice(pagesBase.pathname.length)) || file.origin !== pagesBase.origin) continue;
    const script = document.createElement('script');
    script.src = file.href;
    script.async = false;
    document.head.append(script);
  }
}

async function updatePage() {
  if (!slug || !/^[a-z0-9][a-z0-9-]{0,69}$/.test(slug)) return;
  const response = await fetch(contentOrigin+'/pages-content/'+slug, {
    cache:'no-store', credentials:'omit', signal:AbortSignal.timeout(2100),
  });
  if (response.status !== 200 || !response.headers.get('Content-Type')?.startsWith('text/plain')) return;
  const source = new DOMParser().parseFromString(await response.text(),'text/html');
  if (!source.querySelector('main') || !source.title) return;
  // DOMParser parses noscript contents as markup. Keep those fallbacks out of the scripted page.
  source.querySelectorAll('noscript').forEach(element=>element.remove());
  updateURLs(source.body);
  document.title = source.title;
  const desc = source.querySelector('meta[name=description]');
  if (desc) document.querySelector('meta[name=description]')?.setAttribute('content',desc.content);

  if (shell) {
    document.querySelector('head style')?.remove();
    for (const link of source.querySelectorAll('link[rel=stylesheet]')) {
      link.href = pageURL(link.getAttribute('href'));
      document.head.append(link);
    }
    document.body.className = source.body.className;
    document.body.replaceChildren(...source.body.children);
    loadScripts(source.head.querySelectorAll('script[src]'));
  } else {
    for (const selector of ['body > main','body > .inner-header','body > .editorial-footer']) {
      const old = document.querySelector(selector);
      const live = source.querySelector(selector);
      if (old && live) old.replaceWith(live);
      else if (old) old.remove();
      else if (live) document.querySelector('main')?.before(live);
    }
  }
}

try {
  await updatePage();
} catch {
  // The checked-in pages still work when live content is temporarily unavailable.
} finally {
  loadScripts(document.querySelectorAll('script[type="application/infimalega-script"]'));
}
