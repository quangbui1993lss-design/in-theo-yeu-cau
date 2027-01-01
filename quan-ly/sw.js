// Mở được cả khi mất mạng: trang lấy bản mới trước, không có mạng thì dùng bản đã lưu
const C='xuong-in-1',CO=['./','manifest.webmanifest','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(CO)))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('xuong-in-')&&x!=C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!='GET')return;const own=u.origin==location.origin&&u.pathname.startsWith(new URL('./',location).pathname),f=/^(fonts\.(googleapis|gstatic)\.com|cdn\.jsdelivr\.net)$/.test(u.hostname);if(!own&&!f)return;
 const key=r.mode=='navigate'?new URL('./',location).href:r;
 const net=()=>fetch(r).then(x=>{if(x.ok||x.type=='opaque'){const y=x.clone();e.waitUntil(caches.open(C).then(c=>c.put(key,y)).catch(()=>{}))}return x});
 e.respondWith(f?caches.match(r).then(x=>x||net()):net().catch(()=>caches.match(key).then(x=>x||Response.error())))});
self.addEventListener('notificationclick',e=>{e.notification.close();const go=e.notification.data?.go||'nay',h=new URL('./',location).href;e.waitUntil(self.clients.matchAll({type:'window',includeUncontrolled:true}).then(l=>{const c=l.find(x=>x.url.startsWith(h));if(c){c.postMessage({go});return c.focus()}return self.clients.openWindow(h+'#'+go)}))});
