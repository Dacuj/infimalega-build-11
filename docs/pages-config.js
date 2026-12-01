import {staticPages} from './pages-paths.js';

export const contentOrigin = 'https://infimalega-pages-api.dacuj.chatgpt.site';
export const pagesBase = new URL('./',import.meta.url);

export function mediaURL(path) {
  if (!path) return '';
  if (path.startsWith('/uploads/')) return contentOrigin + path.replace('/uploads/','/pages-upload/');
  return new URL(path.replace(/^\//,''),pagesBase).href;
}

export function pageURL(path) {
  if (/^(?:[a-z][a-z0-9+.-]*:|#|\/\/)/i.test(path)) return path;
  const url = new URL(path.replace(/^\//,''),pagesBase);
  const slug = url.pathname.slice(pagesBase.pathname.length).match(/^([a-z0-9][a-z0-9-]{0,69})\.html$/)?.[1];
  if (!slug || staticPages.has(slug)) return url.href;
  const view = new URL('view.html',pagesBase);
  view.searchParams.set('p',slug);
  view.hash = url.hash;
  return view.href;
}
