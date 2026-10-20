// Page inventory for GA4 tracking plans. Run: agent-browser eval --stdin < page_inventory.js > inventory.json
// Collects structure only (forms, field names/types, CTAs, media, widgets, existing tags) — never field values.
(() => {
  const t = (s, n = 80) => (s || '').replace(/\s+/g, ' ').trim().slice(0, n);
  const host = location.hostname;
  const root = h => h.split('.').slice(-2).join('.');
  const sectionOf = el => { const s = el.parentElement && el.parentElement.closest('section,header,footer,nav,aside,main,form,dialog,[role=dialog]'); if (!s) return 'page'; const h = s.querySelector('h1,h2,h3'); return t(s.id || s.getAttribute('aria-label') || s.getAttribute('name') || (h && h.innerText) || s.tagName.toLowerCase(), 40); };
  const labelOf = el => { let l = ''; if (el.labels && el.labels[0]) { const c = el.labels[0].cloneNode(true); c.querySelectorAll('input,select,textarea,option').forEach(n => n.remove()); l = c.innerText || c.textContent; } return t(l || el.getAttribute('aria-label') || el.placeholder || el.name, 60); };
  const dataAttrs = el => Object.fromEntries([...el.attributes].filter(a => a.name.startsWith('data-')).map(a => [a.name, t(a.value, 60)]));
  const scripts = [...document.scripts].map(s => (s.src || '') + ' ' + s.textContent).join(' ');
  const dl = Array.isArray(window.dataLayer) ? window.dataLayer : [];
  const dlSummary = dl.slice(0, 60).map(e => {
    if (e && typeof e === 'object' && e.length !== undefined && typeof e[0] === 'string') return { gtag: e[0], arg: typeof e[1] === 'string' ? e[1] : Object.keys(e[1] || {}).join(',') };
    return e && typeof e === 'object' ? { event: e.event || null, keys: Object.keys(e).filter(k => k !== 'event') } : { value: typeof e };
  });
  const vendors = { gtag: typeof window.gtag === 'function', gtm: !!window.google_tag_manager, meta_pixel: typeof window.fbq === 'function', hotjar: typeof window.hj === 'function', hubspot: !!window._hsq, segment: !!(window.analytics && window.analytics.track), posthog: !!window.posthog, clarity: typeof window.clarity === 'function', plausible: typeof window.plausible === 'function', cookiebot: !!window.Cookiebot, onetrust: !!window.OneTrust, usercentrics: !!window.UC_UI };
  const clickables = [...document.querySelectorAll('a[href], button, [role=button], input[type=submit], [onclick]')].slice(0, 200).map(el => {
    const href = el.getAttribute('href') || '';
    let kind = el.tagName === 'A' ? 'link' : 'button';
    try { if (/^https?:/.test(href) && new URL(href).hostname !== host) kind = 'outbound'; } catch (e) {}
    try { if (kind === 'outbound' && root(new URL(href).hostname) === root(host)) kind = 'same_site'; } catch (e) {}
    if (/^mailto:|^tel:/.test(href)) kind = href.split(':')[0];
    if (/\.(pdf|docx?|xlsx?|pptx?|csv|zip|txt)(\?|$)/i.test(href)) kind = 'file';
    if (href.startsWith('#')) kind = 'anchor';
    return { kind, text: t(el.innerText || el.value || el.getAttribute('aria-label')), href: t(href, 120), section: sectionOf(el), data: dataAttrs(el) };
  });
  const forms = [...document.forms].map(f => ({ id: f.id, name: f.getAttribute('name'), action: f.getAttribute('action'), method: f.method, fields: [...f.elements].filter(e => e.name || e.type === 'submit').map(e => ({ name: e.name, type: e.type, required: e.required, label: e.type === 'submit' ? t(e.innerText || e.value, 60) : labelOf(e) })) }));
  return {
    page: { url: location.href.split('?')[0], title: document.title, lang: document.documentElement.lang, description: t((document.querySelector('meta[name=description]') || {}).content, 160), headings: [...document.querySelectorAll('h1,h2,h3')].slice(0, 40).map(h => h.tagName + ': ' + t(h.innerText)) },
    existing_tracking: { gtm_ids: [...new Set(scripts.match(/GTM-[A-Z0-9]+/g) || [])], ga4_ids: [...new Set(scripts.match(/G-[A-Z0-9]{6,}/g) || [])], vendors, dataLayer: dlSummary },
    forms, clickables,
    media: [...document.querySelectorAll('iframe, video, audio')].map(m => ({ tag: m.tagName.toLowerCase(), src: t(m.src || m.currentSrc, 120), title: t(m.title) })),
    widgets: { details: [...document.querySelectorAll('details > summary')].map(s => t(s.innerText)), tabs: [...document.querySelectorAll('[role=tab]')].map(s => t(s.innerText)), dialogs: [...document.querySelectorAll('[role=dialog], dialog')].map(d => t(d.getAttribute('aria-label') || d.innerText, 60)), expandables: document.querySelectorAll('[aria-expanded]').length },
    tracking_attributes: [...document.querySelectorAll('[data-track], [data-tracking], [data-event], [data-gtm], [data-analytics], [data-cta], [data-ga]')].slice(0, 50).map(el => ({ text: t(el.innerText, 40), data: dataAttrs(el) }))
  };
})()
