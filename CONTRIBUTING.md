# 🤝 دليل المساهمة

شكراً لاهتمامك بالمساهمة في تطوير نظام إدارة المخزون! 

## 🚀 كيفية البدء

### 1. إعداد بيئة التطوير
```bash
# استنساخ المشروع
git clone <repository-url>
cd inventory-management-system

# إنشاء بيئة افتراضية
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# تثبيت المكتبات
pip install -r requirements.txt
```

### 2. تشغيل التطبيق
```bash
python app.py
# أو
python run.py
```

### 3. الوصول للتطبيق
افتح المتصفح على: `http://localhost:5000`

## 📝 إرشادات الكود

### 🐍 Python
- استخدم Python 3.7+
- اتبع معايير PEP 8
- اكتب تعليقات واضحة
- استخدم أسماء متغيرات وصفية

### 🌐 HTML/CSS/JavaScript
- استخدم HTML5 الصحيح
- اتبع معايير CSS الحديثة
- استخدم JavaScript ES6+
- تأكد من التوافق مع المتصفحات

### 🗄️ قاعدة البيانات
- استخدم SQLite للتطوير
- اكتب استعلامات SQL آمنة
- استخدم المعاملات عند الحاجة
- احفظ نسخ احتياطية

## 🔧 هيكل المشروع

```
📦 inventory-management-system/
├── 📋 app.py              # التطبيق الرئيسي Flask
├── ⚙️  config.py          # إعدادات التطبيق
├── 🗄️  database.py        # إدارة قاعدة البيانات
├── 🛠️  utils.py           # الوظائف المساعدة
├── 📊 demo_data.py        # بيانات تجريبية
├── 🧪 test.py             # اختبارات التطبيق
├── 📚 requirements.txt    # المكتبات المطلوبة
├── 📁 templates/          # قوالب HTML
│   ├── 🔐 login.html
│   ├── 📦 manage_items.html
│   └── 🧾 create_invoice.html
└── 📁 static/             # الملفات الثابتة (CSS/JS)
```

## 🧪 الاختبارات

### تشغيل الاختبارات
```bash
python test.py
```

### إضافة اختبارات جديدة
```python
def test_new_feature():
    """Test new feature functionality"""
    # Arrange
    # Act
    # Assert
    pass
```

## 📋 قائمة المهام

### 🚧 قيد التطوير
- [ ] نظام مستخدمين متعدد
- [ ] تقارير متقدمة
- [ ] API RESTful
- [ ] دعم متعدد اللغات

### 💡 اقتراحات
- [ ] دعم الباركود
- [ ] تطبيق موبايل
- [ ] نظام نسخ احتياطي
- [ ] دعم قواعد بيانات أخرى

## 🐛 الإبلاغ عن الأخطاء

### كيفية الإبلاغ
1. تحقق من وجود مشكلة مماثلة
2. أنشئ تقرير خطأ جديد
3. اصف المشكلة بالتفصيل
4. أرفق رسائل الخطأ
5. اذكر خطوات التكرار

### معلومات مطلوبة
- إصدار Python
- نظام التشغيل
- رسائل الخطأ
- خطوات التكرار
- السلوك المتوقع

## ✨ اقتراح ميزات جديدة

### كيفية الاقتراح
1. تحقق من عدم وجود الميزة
2. اكتب وصفاً مفصلاً
3. اشرح الفائدة
4. اقترح طريقة التنفيذ
5. ارفق أمثلة إذا أمكن

## 📝 إرشادات الالتزام

### رسائل الالتزام
```
feat: add new user management system
fix: resolve database connection issue
docs: update README with new features
style: improve code formatting
refactor: restructure database functions
test: add unit tests for utils
```

### أنواع الالتزامات
- `feat`: ميزة جديدة
- `fix`: إصلاح خطأ
- `docs`: تحديث الوثائق
- `style`: تحسين التنسيق
- `refactor`: إعادة هيكلة
- `test`: إضافة اختبارات

## 🔄 عملية المساهمة

### 1. Fork المشروع
### 2. أنشئ فرع جديد
```bash
git checkout -b feature/new-feature
```
### 3. اكتب التغييرات
### 4. اكتب الاختبارات
### 5. ارفع التغييرات
```bash
git add .
git commit -m "feat: add new feature"
git push origin feature/new-feature
```
### 6. أنشئ Pull Request

## 📞 التواصل

- **المشاكل**: استخدم Issues
- **الاقتراحات**: استخدم Discussions
- **الأسئلة**: استخدم Discussions
- **المساعدة**: استخدم Discussions

## 🎯 أهداف المشروع

### قصيرة المدى
- إصلاح الأخطاء
- تحسين الأداء
- تحديث الوثائق

### متوسطة المدى
- إضافة ميزات جديدة
- تحسين واجهة المستخدم
- توسيع الاختبارات

### طويلة المدى
- تطبيق موبايل
- API عام
- دعم متعدد اللغات

## 🙏 شكر وتقدير

شكراً لجميع المساهمين الذين يساعدون في تطوير هذا المشروع!

---

**معاً نصنع نظام إدارة مخزون أفضل! 🚀**
