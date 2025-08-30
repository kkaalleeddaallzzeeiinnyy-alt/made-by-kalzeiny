# 🚀 دليل النشر والإنتاج - نظام إدارة المخزون

## 🎯 نظرة عامة

هذا الدليل يوضح كيفية نشر نظام إدارة المخزون في بيئة الإنتاج مع إعدادات أمان متقدمة وأداء محسن.

## 🔒 إعدادات الأمان للإنتاج

### 1. تغيير كلمة المرور الافتراضية
```python
# في config.py
DEFAULT_ADMIN_PASSWORD = 'your-strong-password-here'
```

### 2. تغيير المفتاح السري
```python
# في app.py
app.secret_key = 'your-very-long-random-secret-key-here'
```

### 3. إعدادات الجلسة الآمنة
```python
# في config.py
SESSION_COOKIE_SECURE = True  # HTTPS only
SESSION_COOKIE_HTTPONLY = True
PERMANENT_SESSION_LIFETIME = 3600  # 1 hour
```

## 🌐 النشر على الخادم

### الخيار 1: Gunicorn + Nginx (Linux)

#### تثبيت Gunicorn
```bash
pip install gunicorn
```

#### ملف Gunicorn
```python
# gunicorn_config.py
bind = "127.0.0.1:8000"
workers = 4
worker_class = "sync"
worker_connections = 1000
max_requests = 1000
max_requests_jitter = 100
timeout = 30
keepalive = 2
```

#### تشغيل التطبيق
```bash
gunicorn -c gunicorn_config.py app:app
```

#### إعداد Nginx
```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
    
    location /static {
        alias /path/to/your/static/files;
        expires 30d;
    }
}
```

### الخيار 2: Waitress (Windows)

#### تثبيت Waitress
```bash
pip install waitress
```

#### ملف التشغيل
```python
# production_server.py
from waitress import serve
from app import app

if __name__ == '__main__':
    serve(app, host='0.0.0.0', port=8000)
```

### الخيار 3: Docker

#### Dockerfile
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]
```

#### docker-compose.yml
```yaml
version: '3.8'
services:
  web:
    build: .
    ports:
      - "8000:8000"
    volumes:
      - ./data:/app/data
    environment:
      - FLASK_ENV=production
      - SECRET_KEY=your-secret-key
```

## 🗄️ قاعدة البيانات للإنتاج

### SQLite (للأعمال الصغيرة)
```python
# في config.py
DATABASE_PATH = '/var/lib/inventory/inventory.db'
```

### PostgreSQL (للأعمال المتوسطة)
```python
# في config.py
DATABASE_URL = 'postgresql://user:password@localhost/inventory'
```

#### تثبيت PostgreSQL
```bash
# Ubuntu/Debian
sudo apt-get install postgresql postgresql-contrib

# CentOS/RHEL
sudo yum install postgresql postgresql-server
```

#### إنشاء قاعدة البيانات
```sql
CREATE DATABASE inventory;
CREATE USER inventory_user WITH PASSWORD 'strong_password';
GRANT ALL PRIVILEGES ON DATABASE inventory TO inventory_user;
```

### MySQL (للأعمال الكبيرة)
```python
# في config.py
DATABASE_URL = 'mysql://user:password@localhost/inventory'
```

## 🔐 إعدادات HTTPS

### Let's Encrypt (مجاني)
```bash
# تثبيت Certbot
sudo apt-get install certbot python3-certbot-nginx

# الحصول على شهادة
sudo certbot --nginx -d your-domain.com

# تجديد تلقائي
sudo crontab -e
0 12 * * * /usr/bin/certbot renew --quiet
```

### شهادة مدفوعة
```nginx
server {
    listen 443 ssl;
    server_name your-domain.com;
    
    ssl_certificate /path/to/certificate.crt;
    ssl_certificate_key /path/to/private.key;
    
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers ECDHE-RSA-AES256-GCM-SHA512:DHE-RSA-AES256-GCM-SHA512;
    ssl_prefer_server_ciphers off;
}
```

## 📊 مراقبة الأداء

### Logging
```python
# في config.py
import logging
from logging.handlers import RotatingFileHandler

# إعداد التسجيل
if not app.debug:
    file_handler = RotatingFileHandler('logs/inventory.log', maxBytes=10240, backupCount=10)
    file_handler.setFormatter(logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    ))
    file_handler.setLevel(logging.INFO)
    app.logger.addHandler(file_handler)
    app.logger.setLevel(logging.INFO)
    app.logger.info('Inventory system startup')
```

### مراقبة النظام
```bash
# مراقبة الذاكرة
htop

# مراقبة القرص
df -h

# مراقبة الشبكة
iftop

# مراقبة العمليات
ps aux | grep python
```

## 🔄 النسخ الاحتياطي

### نسخ احتياطي تلقائي
```bash
#!/bin/bash
# backup.sh

DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/backup/inventory"
SOURCE_DIR="/var/lib/inventory"

# إنشاء مجلد النسخ الاحتياطي
mkdir -p $BACKUP_DIR

# نسخ قاعدة البيانات
cp $SOURCE_DIR/inventory.db $BACKUP_DIR/inventory_$DATE.db

# نسخ الملفات
tar -czf $BACKUP_DIR/files_$DATE.tar.gz $SOURCE_DIR

# حذف النسخ القديمة (احتفظ بآخر 7 نسخ)
find $BACKUP_DIR -name "*.db" -mtime +7 -delete
find $BACKUP_DIR -name "*.tar.gz" -mtime +7 -delete

echo "Backup completed: $DATE"
```

### جدولة النسخ الاحتياطي
```bash
# إضافة إلى crontab
crontab -e

# نسخ احتياطي يومي في 2 صباحاً
0 2 * * * /path/to/backup.sh
```

## 🚨 الأمان المتقدم

### حماية من الهجمات
```python
# في app.py
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

@app.route('/login', methods=['POST'])
@limiter.limit("5 per minute")
def login():
    # ... existing code
```

### فحص الأمان
```bash
# تثبيت أداة الفحص
pip install bandit

# فحص الكود
bandit -r .

# فحص التبعيات
pip install safety
safety check
```

## 📈 تحسين الأداء

### تخزين مؤقت
```python
# في config.py
from flask_caching import Cache

cache = Cache(config={
    'CACHE_TYPE': 'redis',
    'CACHE_REDIS_URL': 'redis://localhost:6379/0'
})

# في app.py
@app.route('/items')
@cache.cached(timeout=300)  # 5 minutes
def get_items():
    # ... existing code
```

### ضغط الملفات
```python
# في app.py
from flask_compress import Compress

Compress(app)
```

## 🔧 صيانة النظام

### تحديث النظام
```bash
# Ubuntu/Debian
sudo apt-get update && sudo apt-get upgrade

# CentOS/RHEL
sudo yum update

# Windows
# استخدم Windows Update
```

### تحديث Python
```bash
# إنشاء بيئة افتراضية جديدة
python3.11 -m venv venv_new
source venv_new/bin/activate
pip install -r requirements.txt
```

### مراقبة المساحة
```bash
# فحص المساحة المستخدمة
du -sh /var/lib/inventory

# تنظيف الملفات المؤقتة
find /tmp -type f -mtime +7 -delete
```

## 📊 مراقبة الإنتاج

### أدوات المراقبة
- **Prometheus** - جمع المقاييس
- **Grafana** - عرض البيانات
- **Sentry** - تتبع الأخطاء
- **New Relic** - مراقبة الأداء

### مقاييس مهمة
- معدل الاستجابة
- استخدام الذاكرة
- استخدام المعالج
- مساحة القرص
- عدد المستخدمين المتصلين

## 🆘 استكشاف الأخطاء

### مشاكل شائعة
1. **خطأ في قاعدة البيانات**
   - تحقق من الصلاحيات
   - تحقق من المساحة المتاحة

2. **بطء الأداء**
   - تحقق من استخدام الذاكرة
   - تحقق من استعلامات قاعدة البيانات

3. **مشاكل في الشبكة**
   - تحقق من إعدادات Firewall
   - تحقق من إعدادات Nginx

### سجلات الأخطاء
```bash
# سجلات التطبيق
tail -f logs/inventory.log

# سجلات Nginx
tail -f /var/log/nginx/error.log

# سجلات النظام
journalctl -u inventory -f
```

## 🎯 خطة النشر

### المرحلة 1: التحضير
- [ ] اختبار التطبيق محلياً
- [ ] إعداد الخادم
- [ ] تثبيت المتطلبات

### المرحلة 2: النشر
- [ ] رفع الملفات
- [ ] إعداد قاعدة البيانات
- [ ] تكوين الخادم

### المرحلة 3: الاختبار
- [ ] اختبار الوظائف
- [ ] اختبار الأداء
- [ ] اختبار الأمان

### المرحلة 4: الإنتاج
- [ ] تفعيل HTTPS
- [ ] إعداد النسخ الاحتياطي
- [ ] مراقبة النظام

---

**🚀 نظام إدارة المخزون جاهز للإنتاج!**

**تم التطوير مع مراعاة أفضل ممارسات الأمان والأداء**
