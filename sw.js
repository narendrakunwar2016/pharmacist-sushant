// Offline caching for static app files. Change CACHE_VERSION after publishing updates.
const CACHE_VERSION = 'pharmacist-sushant-v1.0.2';
const ASSETS = ['./','./index.html','./styles.css','./app.js','./data/questions.js','./manifest.webmanifest','./icons/icon.svg','./icons/icon-192.png','./icons/icon-512.png'];
self.addEventListener('install',event=>{event.waitUntil(caches.open(CACHE_VERSION).then(cache=>cache.addAll(ASSETS)).then(()=>self.skipWaiting()));});
self.addEventListener('activate',event=>{event.waitUntil(caches.keys().then(names=>Promise.all(names.filter(n=>n!==CACHE_VERSION).map(n=>caches.delete(n)))).then(()=>self.clients.claim()));});
self.addEventListener('fetch',event=>{const url=new URL(event.request.url);if(event.request.method!=='GET'||url.origin!==self.location.origin)return;
  event.respondWith(fetch(event.request).then(response=>{if(response.ok){const clone=response.clone();caches.open(CACHE_VERSION).then(cache=>cache.put(event.request,clone));}return response;}).catch(()=>caches.match(event.request).then(match=>match||caches.match('./index.html'))));
});
