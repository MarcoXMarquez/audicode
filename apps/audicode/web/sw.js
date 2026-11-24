// static/sw.js — Odysseus PWA Service Worker
// Strategy:
//   - HTML (navigation): stale-while-revalidate. Instant open from cache,
//     background refresh so the next open has latest HTML.
//   - JS/CSS (/static/*.js|.css): network-first, cache fallback for offline.
//     (So code/style edits show up on a normal reload, no manual cache clear.)
//   - Other static assets (images/fonts/libs): cache-first with bg refresh.
//   - API / non-GET: never cached.
// Bump CACHE_NAME whenever the precache list or SW logic changes.
const CACHE_NAME = 'odysseus-v336';

// Core shell precached on install so repeat opens are instant without any
// network wait. Keep this list in sync with the <script type="module"> tags
// and <link rel="stylesheet"> in index.html.
const PRECACHE = [
  '/',
  '/static/css/base/style.css',
  '/static/js/core/app.js',
  '/static/js/core/storage.js',
  '/static/js/ui/ui.js',
  '/static/js/ui/markdown.js',
  '/static/js/ui/dragSort.js',
  '/static/js/features/chat/sessions.js',
  '/static/js/features/memory/memory.js',
  '/static/js/features/memory/skills.js',
  '/static/js/core/tourHints.js',
  '/static/js/utils/fileHandler.js',
  '/static/js/utils/voiceRecorder.js',
  '/static/js/features/models/models.js',
  '/static/js/features/memory/rag.js',
  '/static/js/features/chat/presets.js',
  '/static/js/features/research/search.js',
  '/static/js/ui/spinner.js',
  '/static/js/utils/tts-ai.js',
  '/static/js/features/document/document.js',
  '/static/js/features/gallery/gallery.js',
  '/static/js/features/chat/chatRenderer.js',
  '/static/js/utils/codeRunner.js',
  '/static/js/features/chat/chatStream.js',
  '/static/js/features/chat/chat.js',
  '/static/js/features/cookbook/cookbook.js',
  '/static/js/features/chat/search-chat.js',
  '/static/js/features/compare/compare/index.js',
  '/static/js/core/theme.js',
  '/static/js/utils/censor.js',
  '/static/js/features/admin/settings.js',
  '/static/js/features/admin/admin.js',
  '/static/js/core/init.js',
  '/static/js/features/chat/slashCommands.js',
  '/static/js/features/email/emailInbox.js',
  '/static/js/features/email/emailLibrary/utils.js',
  '/static/js/features/email/emailLibrary/signatureFold.js',
  '/static/js/features/email/emailLibrary/state.js',
  '/static/js/features/document/notes.js',
  '/static/js/features/tasks/tasks.js',
  '/static/js/features/calendar/calendar.js',
  '/static/js/features/calendar/calendar/utils.js',
  '/static/js/features/calendar/calendar/reminders.js',
  '/static/js/features/chat/group.js',
  '/static/js/core/keyboard-shortcuts.js',
  '/static/js/core/sidebar-layout.js',
  '/static/js/core/section-management.js',
  '/static/lib/highlight.min.js',
];

self.addEventListener('install', (e) => {
  e.waitUntil(
    caches.open(CACHE_NAME).then(cache =>
      // addAll is atomic — if any item fails, none are cached. Use individual
      // puts so a single 404 can't block the whole install.
      Promise.all(
        PRECACHE.map(url =>
          fetch(url, { cache: 'reload' })
            .then(res => res.ok ? cache.put(url, res) : null)
            .catch(() => null)
        )
      )
    )
  );
  self.skipWaiting();
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches.keys().then(keys =>
      Promise.all(keys.filter(k => k !== CACHE_NAME).map(k => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (e) => {
  const url = new URL(e.request.url);

  // Never touch API calls or non-GET.
  if (url.pathname.startsWith('/api/') || e.request.method !== 'GET') return;

  // HTML navigation: stale-while-revalidate the app shell — but ONLY for the
  // SPA root. Other navigations (e.g. a deep-linked /static/*.html page) must
  // go to the network/static handlers below; otherwise every navigation was
  // served the app index, replacing the page the user actually asked for.
  if (e.request.mode === 'navigate' && url.pathname === '/') {
    e.respondWith(
      caches.open(CACHE_NAME).then(async cache => {
        const cached = await cache.match('/');
        const network = fetch(e.request).then(res => {
          if (res && res.ok) cache.put('/', res.clone());
          return res;
        }).catch(() => cached);
        return cached || network;
      })
    );
    return;
  }

  // JS/CSS: network-first — always try the network so code/style edits show up
  // on a normal reload; fall back to cache only when offline.
  if (url.pathname.startsWith('/static/') && /\.(js|css)(\?|$)/.test(url.pathname + url.search)) {
    e.respondWith(
      fetch(e.request).then(res => {
        if (res && res.ok) {
          const copy = res.clone();
          caches.open(CACHE_NAME).then(cache => cache.put(e.request, copy));
        }
        return res;
      }).catch(() => caches.match(e.request))
    );
    return;
  }

  // Other static assets (images, fonts, libs): cache-first with background refresh.
  if (url.pathname.startsWith('/static/')) {
    e.respondWith(
      caches.open(CACHE_NAME).then(async cache => {
        const cached = await cache.match(e.request);
        const fetching = fetch(e.request).then(res => {
          if (res && res.ok) cache.put(e.request, res.clone());
          return res;
        }).catch(() => cached);
        return cached || fetching;
      })
    );
    return;
  }
});
