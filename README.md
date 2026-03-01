# 🚀 TechPulse — AI Tools & Global Tech News Intelligence Portal

**TechPulse** is a full-stack Django web application that serves as a centralized portal for discovering AI tools and staying updated with the latest technology news. Built with both **Function-Based Views (FBV)** and **Class-Based Views (CBV)** to demonstrate Django's versatility.

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Django](https://img.shields.io/badge/Django-5.0.1-green?logo=django)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?logo=bootstrap)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 📋 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Architecture](#-project-architecture)
- [Screenshots](#-screenshots)
- [Getting Started](#-getting-started)
- [Step-by-Step Creation Guide](#-step-by-step-creation-guide)
- [API Endpoints](#-api-endpoints)
- [Contributing](#-contributing)
- [License](#-license)

---

## ✨ Features

### 🔧 AI Tools Module
- Browse, search, and filter AI tools by category
- Add new tools via a user-friendly form
- Categories include: AI Chatbot, Image Generation, Code Assistant, Video Generation, Audio & Music, and more
- Trending tools highlight
- Detailed tool pages with related news articles

### 📰 News Module
- View technology news articles with publish/draft/archive workflow
- Filter news by associated tool
- Full-text search across titles, content, and summaries
- Image uploads for news articles
- Related articles sidebar

### 🛠 Technical Highlights
- **Dual View Pattern**: Every feature is implemented in both FBV and CBV styles
- **Django Admin Panel**: Full admin interface for managing tools and news
- **Responsive Design**: Bootstrap 5.3 for mobile-first layouts
- **Media Handling**: Image uploads with Django's media file system
- **Pagination**: Built-in pagination for CBV list views
- **Search & Filtering**: Dynamic filtering with Django Q objects

---

## 🧰 Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python 3.11** | Backend language |
| **Django 5.0.1** | Web framework |
| **SQLite** | Database (development) |
| **Bootstrap 5.3** | Frontend CSS framework |
| **HTML5 / CSS3** | Templates and styling |
| **JavaScript** | Client-side interactions |
| **Pillow** | Image processing for uploads |

---

## 🏗 Project Architecture

```
techpulse/                          # Project root (contains manage.py)
├── manage.py                       # Django management script
├── db.sqlite3                      # SQLite database
│
├── techpulse/                      # Project configuration
│   ├── settings.py                 # Django settings
│   ├── urls.py                     # Root URL configuration
│   ├── wsgi.py                     # WSGI entry point
│   └── asgi.py                     # ASGI entry point
│
├── tools/                          # AI Tools app
│   ├── models.py                   # Tool model with category choices
│   ├── views.py                    # FBV + CBV views
│   ├── forms.py                    # ToolForm (ModelForm)
│   ├── urls.py                     # Tool URL patterns
│   ├── admin.py                    # Admin registration
│   └── migrations/                 # Database migrations
│
├── news/                           # News app
│   ├── models.py                   # News model (ForeignKey to Tool)
│   ├── views.py                    # FBV + CBV views
│   ├── forms.py                    # NewsForm (ModelForm)
│   ├── urls.py                     # News URL patterns
│   ├── admin.py                    # Admin registration
│   └── migrations/                 # Database migrations
│
├── templates/                      # Global templates
│   ├── base.html                   # Base template with navbar & footer
│   ├── home.html                   # Homepage
│   ├── tools/                      # Tool templates (FBV + CBV)
│   └── news/                       # News templates (FBV + CBV)
│
├── static/                         # Static files
│   ├── css/style.css               # Custom styles
│   └── js/main.js                  # Custom JavaScript
│
└── media/                          # User-uploaded files
    └── news_images/                # News article images
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Parziiiival/TechPulse-AI-Tools-and-Global-Tech-News-Intelligence-Portal..git
   cd TechPulse-AI-Tools-and-Global-Tech-News-Intelligence-Portal.
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install django pillow
   ```

4. **Navigate to the project directory**
   ```bash
   cd techpulse
   ```

5. **Run database migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser** (for admin panel access)
   ```bash
   python manage.py createsuperuser
   ```

7. **Start the development server**
   ```bash
   python manage.py runserver
   ```

8. **Open your browser** and visit:
   - **Homepage**: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
   - **Admin Panel**: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)
   - **News Section**: [http://127.0.0.1:8000/news/](http://127.0.0.1:8000/news/)

---

## 📖 Step-by-Step Creation Guide

Follow these steps to recreate this project from scratch:

### Step 1: Create the Django Project

```bash
# Install Django
pip install django pillow

# Create the project
django-admin startproject techpulse
cd techpulse
```

### Step 2: Create the Apps

```bash
python manage.py startapp tools
python manage.py startapp news
```

### Step 3: Register Apps in Settings

Edit `techpulse/settings.py`:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'tools.apps.ToolsConfig',    # Add this
    'news.apps.NewsConfig',      # Add this
]
```

Also configure templates, static files, and media:

```python
TEMPLATES = [
    {
        'DIRS': [BASE_DIR / 'templates'],  # Global templates directory
        ...
    },
]

# Static files
STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']

# Media files
MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

### Step 4: Define Models

**`tools/models.py`** — The Tool model with category choices:

```python
from django.db import models

class Tool(models.Model):
    CATEGORY_CHOICES = [
        ('AI Chatbot', 'AI Chatbot'),
        ('Image Generation', 'Image Generation'),
        ('Code Assistant', 'Code Assistant'),
        ('Video Generation', 'Video Generation'),
        ('Audio & Music', 'Audio & Music'),
        ('Writing & Content', 'Writing & Content'),
        ('Data & Analytics', 'Data & Analytics'),
        ('Productivity', 'Productivity'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
    is_trending = models.BooleanField(default=False)

    def __str__(self):
        return self.name
```

**`news/models.py`** — The News model linked to Tool:

```python
from django.db import models
from django.urls import reverse
from tools.models import Tool

class News(models.Model):
    STATUS_CHOICES = [
        ('DRAFT', 'Draft'),
        ('PUBLISHED', 'Published'),
        ('ARCHIVED', 'Archived'),
    ]

    title = models.CharField(max_length=200, unique=True)
    content = models.TextField()
    summary = models.TextField(max_length=500, blank=True)
    tool = models.ForeignKey(Tool, on_delete=models.CASCADE, related_name='news_articles')
    author = models.CharField(max_length=100, default='Admin')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PUBLISHED')
    image = models.ImageField(upload_to='news_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        ordering = ['-published_at', '-created_at']
        verbose_name_plural = 'News'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('news:news_detail', kwargs={'pk': self.pk})
```

### Step 5: Create Forms

**`tools/forms.py`**:

```python
from django import forms
from .models import Tool

class ToolForm(forms.ModelForm):
    class Meta:
        model = Tool
        fields = ['name', 'company', 'category', 'is_trending']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'company': forms.TextInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'is_trending': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
```

**`news/forms.py`**:

```python
from django import forms
from .models import News

class NewsForm(forms.ModelForm):
    class Meta:
        model = News
        fields = ['title', 'content', 'tool', 'author', 'status']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 6}),
            'tool': forms.Select(attrs={'class': 'form-control'}),
            'author': forms.TextInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }
```

### Step 6: Write Views (FBV + CBV)

Each app has both **Function-Based Views** and **Class-Based Views**. See `tools/views.py` and `news/views.py` for the complete implementations including:

- **List Views** — Display all items with search and filtering
- **Detail Views** — Show individual item details with related content
- **Create Views** — Forms for adding new items

### Step 7: Configure URLs

**`techpulse/urls.py`** (root):

```python
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(('tools.urls', 'tools'), namespace='tools')),
    path('news/', include(('news.urls', 'news'), namespace='news')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
```

**`tools/urls.py`**:

```python
from django.urls import path
from . import views

app_name = 'tools'

urlpatterns = [
    path('', views.tool_list, name='tool_list'),
    path('tool/<int:pk>/', views.tool_detail, name='tool_detail'),
    path('tool/create/', views.create_tool, name='create_tool'),
    path('cbv/', views.ToolListView.as_view(), name='tool_list_cbv'),
    path('cbv/<int:pk>/', views.ToolDetailView.as_view(), name='tool_detail_cbv'),
    path('cbv/create/', views.ToolCreateView.as_view(), name='create_tool_cbv'),
]
```

**`news/urls.py`**:

```python
from django.urls import path
from . import views
from .views import NewsListView, NewsDetailView, NewsCreateView

app_name = 'news'

urlpatterns = [
    path('', NewsListView.as_view(), name='news_list'),
    path('<int:pk>/', NewsDetailView.as_view(), name='news_detail'),
    path('create/', views.create_news, name='create_news'),
    path('cbv/', NewsListView.as_view(), name='news_list_cbv'),
    path('cbv/<int:pk>/', NewsDetailView.as_view(), name='news_detail_cbv'),
    path('cbv/create/', NewsCreateView.as_view(), name='create_news_cbv'),
]
```

### Step 8: Create Templates

Create the `templates/` directory at the project root with:

- `base.html` — Base layout with navbar, footer, Bootstrap CDN
- `tools/tool_list.html`, `tool_detail.html`, `tool_form.html` — FBV templates
- `tools/tool_list_cbv.html`, `tool_detail_cbv.html`, `tool_form_cbv.html` — CBV templates
- `news/news_list.html`, `news_detail.html`, `news_form.html` — FBV templates
- `news/news_list_cbv.html`, `news_detail_cbv.html`, `news_form_cbv.html` — CBV templates

### Step 9: Register Admin Models

**`tools/admin.py`**:

```python
from django.contrib import admin
from .models import Tool

@admin.register(Tool)
class ToolAdmin(admin.ModelAdmin):
    list_display = ['name', 'company', 'category', 'is_trending']
    list_filter = ['category', 'is_trending']
    search_fields = ['name', 'company']
```

**`news/admin.py`**:

```python
from django.contrib import admin
from .models import News

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'tool', 'author', 'status']
    list_filter = ['status', 'tool']
    search_fields = ['title', 'content', 'author']
```

### Step 10: Run Migrations and Start the Server

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

---

## 🔗 API Endpoints

| URL Pattern | Name | View Type | Description |
|------------|------|-----------|-------------|
| `/` | `tool_list` | FBV | List all tools |
| `/tool/<id>/` | `tool_detail` | FBV | Tool detail page |
| `/tool/create/` | `create_tool` | FBV | Add new tool |
| `/cbv/` | `tool_list_cbv` | CBV | List tools (paginated) |
| `/news/` | `news_list` | CBV | List all news |
| `/news/<id>/` | `news_detail` | CBV | News detail page |
| `/news/create/` | `create_news` | FBV | Add new article |
| `/admin/` | `admin` | — | Django admin panel |

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

> Built with ❤️ using Django | **TechPulse** — Your gateway to AI tools and tech news.
