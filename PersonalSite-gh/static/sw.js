// Simple service worker for performance optimization
const CACHE_NAME = 'prasham-site-v1';
const urlsToCache = [
  '/',
  '/css/main.css',
  '/css/custom.css',
  '/css/dark.css',
  '/js/performance.js'
];

self.addEventListener('install', (event) => {
  // @ts-ignore - Service Worker install event
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then((cache) => {
        return cache.addAll(urlsToCache);
      })
  );
});

self.addEventListener('fetch', (event) => {
  // @ts-ignore - Service Worker fetch event
  event.respondWith(
    // @ts-ignore - Service Worker fetch event
    caches.match(event.request)
      .then((response) => {
        // Return cached version or fetch from network
        // @ts-ignore - Service Worker fetch event
        return response || fetch(event.request);
      }
    )
  );
});