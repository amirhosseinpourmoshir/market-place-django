// فایل: static/admin/js/sw.js

const CACHE_NAME = 'jazzmin-admin-v1.0.0';
const urlsToCache = [
    '/static/admin/css/custom_jazzmin.css',
    '/static/admin/js/custom_jazzmin.js',
    '/static/admin/fonts/IRANSans.woff2',
    '/static/admin/img/logo.png',
    '/admin/',
];

// نصب Service Worker
self.addEventListener('install', function(event) {
    event.waitUntil(
        caches.open(CACHE_NAME)
            .then(function(cache) {
                console.log('Cache opened');
                return cache.addAll(urlsToCache);
            })
    );
});

// فعال‌سازی Service Worker
self.addEventListener('activate', function(event) {
    event.waitUntil(
        caches.keys().then(function(cacheNames) {
            return Promise.all(
                cacheNames.map(function(cacheName) {
                    if (cacheName !== CACHE_NAME) {
                        console.log('Deleting old cache:', cacheName);
                        return caches.delete(cacheName);
                    }
                })
            );
        })
    );
});

// مدیریت درخواست‌ها
self.addEventListener('fetch', function(event) {
    event.respondWith(
        caches.match(event.request)
            .then(function(response) {
                // بازگرداندن فایل از cache اگر موجود باشد
                if (response) {
                    return response;
                }
                
                // در غیر این صورت از شبکه دریافت کن
                return fetch(event.request).then(
                    function(response) {
                        // بررسی اینکه response معتبر است
                        if (!response || response.status !== 200 || response.type !== 'basic') {
                            return response;
                        }
                        
                        // کلون کردن response
                        var responseToCache = response.clone();
                        
                        caches.open(CACHE_NAME)
                            .then(function(cache) {
                                cache.put(event.request, responseToCache);
                            });
                        
                        return response;
                    }
                );
            })
            .catch(function() {
                // در صورت عدم دسترسی به شبکه، صفحه offline نمایش بده
                if (event.request.destination === 'document') {
                    return new Response(`
                        <!DOCTYPE html>
                        <html dir="rtl" lang="fa">
                        <head>
                            <meta charset="UTF-8">
                            <meta name="viewport" content="width=device-width, initial-scale=1.0">
                            <title>عدم دسترسی به اینترنت</title>
                            <style>
                                body {
                                    font-family: IRANSans, sans-serif;
                                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                                    color: white;
                                    text-align: center;
                                    padding: 50px 20px;
                                    margin: 0;
                                    min-height: 100vh;
                                    display: flex;
                                    flex-direction: column;
                                    justify-content: center;
                                    align-items: center;
                                }
                                .offline-container {
                                    background: rgba(255,255,255,0.1);
                                    backdrop-filter: blur(20px);
                                    border-radius: 20px;
                                    padding: 40px;
                                    max-width: 500px;
                                    border: 1px solid rgba(255,255,255,0.2);
                                }
                                .offline-icon {
                                    font-size: 80px;
                                    margin-bottom: 20px;
                                }
                                h1 {
                                    margin: 0 0 20px 0;
                                    font-size: 28px;
                                }
                                p {
                                    margin: 0 0 30px 0;
                                    font-size: 16px;
                                    line-height: 1.6;
                                    opacity: 0.9;
                                }
                                .retry-btn {
                                    background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
                                    color: white;
                                    border: none;
                                    padding: 15px 30px;
                                    border-radius: 12px;
                                    font-size: 16px;
                                    font-weight: 600;
                                    cursor: pointer;
                                    transition: all 0.3s ease;
                                }
                                .retry-btn:hover {
                                    transform: translateY(-2px);
                                    box-shadow: 0 10px 25px rgba(0,0,0,0.3);
                                }
                            
                            </style>
                        </head>
                        <body>
                            <div class="offline-container">
                                <div class="offline-icon">📡</div>
                                <h1>عدم دسترسی به اینترنت</h1>
                                <p>متأسفانه اتصال اینترنت شما قطع شده است. لطفاً اتصال خود را بررسی کرده و مجدداً تلاش کنید.</p>
                                <button class="retry-btn" onclick="window.location.reload()">تلاش مجدد</button>
                            </div>
                            
                            <script>
                                // بررسی خودکار اتصال
                                function checkConnection() {
                                    if (navigator.onLine) {
                                        window.location.reload();
                                    }
                                }
                                
                                window.addEventListener('online', checkConnection);
                                
                                // بررسی هر 5 ثانیه
                                setInterval(checkConnection, 5000);
                            </script>
                        </body>
                        </html>
                    `, {
                        headers: {
                            'Content-Type': 'text/html; charset=utf-8'
                        }
                    });
                }
            })
    );
});

// مدیریت پیام‌های sync در پس‌زمینه
self.addEventListener('sync', function(event) {
    if (event.tag === 'background-sync') {
        event.waitUntil(doBackgroundSync());
    }
});

function doBackgroundSync() {
    // انجام عملیات sync در پس‌زمینه
    return new Promise((resolve) => {
        console.log('Background sync performed');
        resolve();
    });
}

// مدیریت push notifications
self.addEventListener('push', function(event) {
    const options = {
        body: event.data ? event.data.text() : 'پیام جدید دریافت شد',
        icon: '/static/admin/img/notification-icon.png',
        badge: '/static/admin/img/badge-icon.png',
        vibrate: [100, 50, 100],
        data: {
            dateOfArrival: Date.now(),
            primaryKey: 1
        },
        actions: [
            {
                action: 'explore',
                title: 'مشاهده',
                icon: '/static/admin/img/checkmark.png'
            },
            {
                action: 'close',
                title: 'بستن',
                icon: '/static/admin/img/xmark.png'
            }
        ]
    };
    
    event.waitUntil(
        self.registration.showNotification('پنل مدیریت', options)
    );
});

// مدیریت کلیک روی notification
self.addEventListener('notificationclick', function(event) {
    event.notification.close();
    
    if (event.action === 'explore') {
        event.waitUntil(
            clients.openWindow('/admin/')
        );
    }
});
