```python
# manage.py
#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django."
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
```

```python
# mysite/__init__.py
```

```python
# mysite/settings.py
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-change-me-in-production-2026'

DEBUG = True

ALLOWED_HOSTS = ['localhost', '127.0.0.1']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'articles',
    'django_ckeditor_5',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'mysite.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'mysite.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'ru'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

CKEDITOR_5_UPLOAD_FILE_TYPES = ['jpg', 'jpeg', 'png', 'gif', 'webp']

CKEDITOR_5_CONFIGS = {
    'default': {
        'toolbar': [
            'heading', '|',
            'bold', 'italic', 'link', 'bulletedList', 'numberedList', 'blockQuote',
            '|',
            'imageUpload', 'imageInsert',
            '|',
            'insertTable', 'mediaEmbed',
            '|',
            'undo', 'redo', '|',
            'fontSize', 'fontFamily', 'fontColor', 'fontBackgroundColor',
            '|',
            'alignment',
            '|',
            'highlight', 'horizontalLine', 'htmlEmbed',
        ],
        'language': 'ru',
        'image': {
            'toolbar': ['imageTextAlternative', '|', 'imageStyle:inline', 'imageStyle:block', 'imageStyle:side'],
            'upload': {
                'types': ['jpeg', 'png', 'gif', 'webp']
            }
        },
        'table': {
            'contentToolbar': ['tableColumn', 'tableRow', 'mergeTableCells', 'tableProperties', 'tableCellProperties']
        },
        'heading': {
            'options': [
                {'model': 'paragraph', 'title': 'Paragraph', 'class': 'ck-heading_paragraph'},
                {'model': 'heading1', 'view': 'h1', 'title': 'Heading 1', 'class': 'ck-heading_heading1'},
                {'model': 'heading2', 'view': 'h2', 'title': 'Heading 2', 'class': 'ck-heading_heading2'},
                {'model': 'heading3', 'view': 'h3', 'title': 'Heading 3', 'class': 'ck-heading_heading3'},
            ]
        },
    },
    'minimal': {
        'toolbar': ['heading', '|', 'bold', 'italic', 'link', '|', 'bulletedList', 'numberedList', '|', 'undo', 'redo'],
        'language': 'ru',
    }
}

# CKEditor 5 requires upload permission
CKEDITOR_5_ALLOW_ALL_FILE_TYPES = False
CKEDITOR_5_FILE_STORAGE = 'articles.storage.OverwriteStorage'

# Login redirect
LOGIN_URL = 'articles:login'
LOGIN_REDIRECT_URL = 'articles:article_list'
LOGOUT_REDIRECT_URL = 'articles:article_list'
```

```python
# mysite/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('ckeditor5/', include('django_ckeditor_5.urls')),
    path('', include('articles.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

```python
# mysite/wsgi.py
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
application = get_wsgi_application()
```

```python
# articles/__init__.py
```

```python
# articles/storage.py
import os
from django.core.files.storage import FileSystemStorage
from django.conf import settings


class OverwriteStorage(FileSystemStorage):
    def get_available_name(self, name, max_length=None):
        if self.exists(name):
            os.remove(os.path.join(settings.MEDIA_ROOT, name))
        return name
```

```python
# articles/models.py
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Article(models.Model):
    title = models.CharField(
        max_length=200,
        verbose_name='Заголовок статьи'
    )
    slug = models.SlugField(
        max_length=200,
        unique=True,
        verbose_name='URL-идентификатор'
    )
    content = models.TextField(
        verbose_name='Содержимое статьи'
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='articles',
        verbose_name='Автор'
    )
    featured_image = models.ImageField(
        upload_to='articles/',
        blank=True,
        null=True,
        verbose_name='Изображение статьи'
    )
    is_published = models.BooleanField(
        default=True,
        verbose_name='Опубликовано'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'

    def __str__(self):
        return self.title

    def get_excerpt(self, length=200):
        from django.utils.html import strip_tags
        text = strip_tags(self.content)
        if len(text) > length:
            return text[:length] + '...'
        return text
```

```python
# articles/forms.py
from django import forms
from django_ckeditor_5.widgets import CKEditor5Widget
from .models import Article


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'slug', 'content', 'featured_image', 'is_published']
        widgets = {
            'content': CKEditor5Widget(
                attrs={'class': 'django_ckeditor_5'},
                config_name='default'
            ),
            'title': forms.TextInput(attrs={
                'placeholder': 'Введите заголовок статьи...',
                'class': 'form-input'
            }),
            'slug': forms.TextInput(attrs={
                'placeholder': 'url-identifikator-stati',
                'class': 'form-input'
            }),
            'is_published': forms.CheckboxInput(attrs={
                'class': 'form-checkbox'
            }),
        }
        labels = {
            'title': 'Заголовок',
            'slug': 'URL-идентификатор',
            'content': 'Содержимое',
            'featured_image': 'Изображение',
            'is_published': 'Опубликовать',
        }
```

```python
# articles/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.utils.text import slugify
from django.contrib.auth import views as auth_views
from django.urls import reverse_lazy
from .models import Article
from .forms import ArticleForm


def article_list(request):
    query = request.GET.get('q', '')
    articles = Article.objects.filter(is_published=True)
    if query:
        articles = articles.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        )
    return render(request, 'articles/article_list.html', {
        'articles': articles,
        'query': query,
    })


def article_detail(request, slug):
    article = get_object_or_404(Article, slug=slug, is_published=True)
    return render(request, 'articles/article_detail.html', {
        'article': article,
    })


@login_required
def article_create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            if not article.slug:
                article.slug = slugify(article.title)
            article.save()
            messages.success(request, 'Статья успешно создана!')
            return redirect('articles:article_detail', slug=article.slug)
    else:
        form = ArticleForm()
    return render(request, 'articles/article_form.html', {
        'form': form,
        'action': 'create',
    })


@login_required
def article_edit(request, slug):
    article = get_object_or_404(Article, slug=slug)
    if article.author != request.user:
        messages.error(request, 'У вас нет прав для редактирования этой статьи.')
        return redirect('articles:article_list')

    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES, instance=article)
        if form.is_valid():
            article = form.save(commit=False)
            if not article.slug:
                article.slug = slugify(article.title)
            article.save()
            messages.success(request, 'Статья успешно обновлена!')
            return redirect('articles:article_detail', slug=article.slug)
    else:
        form = ArticleForm(instance=article)

    return render(request, 'articles/article_form.html', {
        'form': form,
        'article': article,
        'action': 'edit',
    })


@login_required
def article_delete(request, slug):
    article = get_object_or_404(Article, slug=slug)
    if article.author != request.user:
        messages.error(request, 'У вас нет прав для удаления этой статьи.')
        return redirect('articles:article_list')

    if request.method == 'POST':
        article.delete()
        messages.success(request, 'Статья успешно удалена.')
        return redirect('articles:article_list')

    return render(request, 'articles/article_confirm_delete.html', {
        'article': article,
    })


@login_required
def my_articles(request):
    articles = Article.objects.filter(author=request.user).order_by('-created_at')
    return render(request, 'articles/my_articles.html', {
        'articles': articles,
    })


class CustomLoginView(auth_views.LoginView):
    template_name = 'articles/login.html'
    redirect_authenticated_user = True
```

```python
# articles/urls.py
from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

app_name = 'articles'

urlpatterns = [
    path('', views.article_list, name='article_list'),
    path('article/<slug:slug>/', views.article_detail, name='article_detail'),
    path('create/', views.article_create, name='article_create'),
    path('edit/<slug:slug>/', views.article_edit, name='article_edit'),
    path('delete/<slug:slug>/', views.article_delete, name='article_delete'),
    path('my-articles/', views.my_articles, name='my_articles'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='articles:article_list'), name='logout'),
]
```

```python
# articles/admin.py
from django.contrib import admin
from .models import Article

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'is_published', 'created_at', 'updated_at')
    list_filter = ('is_published', 'author', 'created_at')
    search_fields = ('title', 'content')
    prepopulated_fields = {'slug': ('title',)}
```

```python
# articles/apps.py
from django.apps import AppConfig


class ArticlesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'articles'
    verbose_name = 'Статьи'
```

```html
<!-- articles/templates/articles/base.html -->
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}Морской Вестник{% endblock %}</title>
    {% load static %}
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
    {{ form.media.css }}
    <style>
        :root {
            --deep-ocean: #0a1628;
            --navy: #1a2a4a;
            --sea-blue: #1e3a5f;
            --ocean-blue: #2563eb;
            --sky-blue: #60a5fa;
            --light-blue: #bfdbfe;
            --foam: #e8f0fe;
            --sand: #f5f0e8;
            --shell: #faf8f5;
            --pearl: #ffffff;
            --coral: #f97316;
            --seaweed: #15803d;
            --anchor-gray: #64748b;
            --text-dark: #1e293b;
            --text-medium: #475569;
            --text-light: #94a3b8;
            --wave-blue: #3b82f6;
            --teal: #0d9488;
            --shadow-sm: 0 1px 2px rgba(10, 22, 40, 0.05);
            --shadow-md: 0 4px 6px -1px rgba(10, 22, 40, 0.1), 0 2px 4px -2px rgba(10, 22, 40, 0.1);
            --shadow-lg: 0 10px 15px -3px rgba(10, 22, 40, 0.1), 0 4px 6px -4px rgba(10, 22, 40, 0.1);
            --shadow-xl: 0 20px 25px -5px rgba(10, 22, 40, 0.1), 0 8px 10px -6px rgba(10, 22, 40, 0.1);
            --radius-sm: 6px;
            --radius-md: 12px;
            --radius-lg: 16px;
            --radius-xl: 24px;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: var(--shell);
            color: var(--text-dark);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
        }

        /* Wave Animation */
        .wave-container {
            position: fixed;
            bottom: 0;
            left: 0;
            width: 100%;
            height: 120px;
            z-index: -1;
            overflow: hidden;
            pointer-events: none;
        }

        .wave-container svg {
            position: absolute;
            bottom: 0;
            width: 200%;
            height: 100%;
            animation: wave-move 15s linear infinite;
        }

        .wave-container svg:nth-child(2) {
            animation: wave-move 20s linear infinite reverse;
            opacity: 0.5;
            bottom: 10px;
        }

        @keyframes wave-move {
            0% { transform: translateX(0); }
            100% { transform: translateX(-50%); }
        }

        /* Header */
        .header {
            background: linear-gradient(135deg, var(--deep-ocean) 0%, var(--navy) 50%, var(--sea-blue) 100%);
            position: sticky;
            top: 0;
            z-index: 100;
            box-shadow: var(--shadow-lg);
        }

        .header-inner {
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 24px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            height: 72px;
        }

        .logo {
            display: flex;
            align-items: center;
            gap: 12px;
            text-decoration: none;
            color: var(--pearl);
        }

        .logo-icon {
            width: 40px;
            height: 40px;
        }

        .logo-text {
            font-family: 'Playfair Display', serif;
            font-size: 1.5rem;
            font-weight: 700;
            letter-spacing: -0.02em;
        }

        .logo-sub {
            font-size: 0.7rem;
            font-weight: 400;
            opacity: 0.7;
            letter-spacing: 0.15em;
            text-transform: uppercase;
        }

        .header-nav {
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .nav-link {
            padding: 8px 16px;
            color: var(--light-blue);
            text-decoration: none;
            font-size: 0.875rem;
            font-weight: 500;
            border-radius: var(--radius-sm);
            transition: all 0.2s ease;
        }

        .nav-link:hover {
            color: var(--pearl);
            background: rgba(255, 255, 255, 0.1);
        }

        .nav-link.active {
            color: var(--pearl);
            background: rgba(255, 255, 255, 0.15);
        }

        .btn-nav-primary {
            padding: 8px 20px;
            background: var(--ocean-blue);
            color: var(--pearl);
            border: none;
            border-radius: var(--radius-sm);
            font-size: 0.875rem;
            font-weight: 600;
            text-decoration: none;
            transition: all 0.2s ease;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            gap: 6px;
        }

        .btn-nav-primary:hover {
            background: var(--wave-blue);
            transform: translateY(-1px);
            box-shadow: 0 4px 12px rgba(37, 99, 235, 0.4);
        }

        .user-badge {
            display: flex;
            align-items: center;
            gap: 8px;
            padding: 4px 12px 4px 4px;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 20px;
            color: var(--pearl);
            font-size: 0.8rem;
        }

        .user-avatar {
            width: 32px;
            height: 32px;
            background: var(--ocean-blue);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 600;
            font-size: 0.75rem;
            color: var(--pearl);
        }

        .user-badge .logout-link {
            color: var(--light-blue);
            text-decoration: none;
            font-size: 0.75rem;
            padding: 2px 8px;
            border-radius: 10px;
            transition: all 0.2s;
        }

        .user-badge .logout-link:hover {
            color: var(--pearl);
            background: rgba(255, 255, 255, 0.15);
        }

        /* Messages */
        .messages {
            max-width: 1200px;
            margin: 20px auto 0;
            padding: 0 24px;
            width: 100%;
        }

        .message {
            padding: 14px 20px;
            border-radius: var(--radius-md);
            margin-bottom: 8px;
            font-size: 0.875rem;
            font-weight: 500;
            animation: slideDown 0.3s ease;
        }

        @keyframes slideDown {
            from { opacity: 0; transform: translateY(-10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .message.success {
            background: #ecfdf5;
            color: var(--seaweed);
            border: 1px solid #a7f3d0;
        }

        .message.error {
            background: #fef2f2;
            color: #dc2626;
            border: 1px solid #fecaca;
        }

        .message.info {
            background: #eff6ff;
            color: var(--ocean-blue);
            border: 1px solid #bfdbfe;
        }

        /* Main */
        .main-content {
            flex: 1;
            max-width: 1200px;
            margin: 0 auto;
            padding: 32px 24px 80px;
            width: 100%;
        }

        /* Hero Section */
        .hero {
            background: linear-gradient(135deg, var(--navy) 0%, var(--sea-blue) 100%);
            border-radius: var(--radius-xl);
            padding: 48px;
            margin-bottom: 40px;
            position: relative;
            overflow: hidden;
        }

        .hero::before {
            content: '';
            position: absolute;
            top: -50%;
            right: -20%;
            width: 500px;
            height: 500px;
            background: radial-gradient(circle, rgba(96, 165, 250, 0.15) 0%, transparent 70%);
            border-radius: 50%;
        }

        .hero::after {
            content: '';
            position: absolute;
            bottom: -30%;
            left: -10%;
            width: 400px;
            height: 400px;
            background: radial-gradient(circle, rgba(13, 148, 136, 0.1) 0%, transparent 70%);
            border-radius: 50%;
        }

        .hero h1 {
            font-family: 'Playfair Display', serif;
            font-size: 2.5rem;
            color: var(--pearl);
            margin-bottom: 12px;
            position: relative;
            z-index: 1;
        }

        .hero p {
            color: var(--light-blue);
            font-size: 1.1rem;
            line-height: 1.6;
            max-width: 600px;
            position: relative;
            z-index: 1;
        }

        /* Search */
        .search-bar {
            display: flex;
            gap: 12px;
            margin-bottom: 32px;
        }

        .search-input {
            flex: 1;
            padding: 14px 20px;
            border: 2px solid var(--light-blue);
            border-radius: var(--radius-md);
            font-size: 0.95rem;
            background: var(--pearl);
            color: var(--text-dark);
            transition: all 0.2s;
            font-family: inherit;
        }

        .search-input:focus {
            outline: none;
            border-color: var(--ocean-blue);
            box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.1);
        }

        .search-input::placeholder {
            color: var(--text-light);
        }

        .btn-search {
            padding: 14px 28px;
            background: var(--ocean-blue);
            color: var(--pearl);
            border: none;
            border-radius: var(--radius-md);
            font-weight: 600;
            font-size: 0.95rem;
            cursor: pointer;
            transition: all 0.2s;
            font-family: inherit;
        }

        .btn-search:hover {
            background: var(--wave-blue);
        }

        /* Article Cards Grid */
        .articles-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
            gap: 24px;
        }

        .article-card {
            background: var(--pearl);
            border-radius: var(--radius-lg);
            overflow: hidden;
            box-shadow: var(--shadow-md);
            transition: all 0.3s ease;
            border: 1px solid rgba(30, 58, 95, 0.06);
        }

        .article-card:hover {
            transform: translateY(-4px);
            box-shadow: var(--shadow-xl);
        }

        .article-card-image {
            height: 200px;
            background: linear-gradient(135deg, var(--sea-blue), var(--navy));
            position: relative;
            overflow: hidden;
        }

        .article-card-image img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }

        .article-card-image .placeholder-wave {
            width: 100%;
            height: 100%;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .article-card-body {
            padding: 24px;
        }

        .article-meta {
            display: flex;
            align-items: center;
            gap: 12px;
            margin-bottom: 12px;
            font-size: 0.8rem;
            color: var(--text-light);
        }

        .article-author-badge {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 4px 10px;
            background: var(--foam);
            border-radius: 20px;
            color: var(--ocean-blue);
            font-weight: 500;
        }

        .article-date {
            display: flex;
            align-items: center;
            gap: 4px;
        }

        .article-card h3 {
            font-family: 'Playfair Display', serif;
            font-size: 1.25rem;
            margin-bottom: 8px;
            line-height: 1.3;
        }

        .article-card h3 a {
            color: var(--text-dark);
            text-decoration: none;
            transition: color 0.2s;
        }

        .article-card h3 a:hover {
            color: var(--ocean-blue);
        }

        .article-excerpt {
            color: var(--text-medium);
            font-size: 0.9rem;
            line-height: 1.6;
            margin-bottom: 16px;
        }

        .btn-read-more {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            color: var(--ocean-blue);
            font-weight: 600;
            font-size: 0.875rem;
            text-decoration: none;
            padding: 6px 0;
            border-bottom: 2px solid transparent;
            transition: all 0.2s;
        }

        .btn-read-more:hover {
            border-bottom-color: var(--ocean-blue);
        }

        .btn-read-more .arrow {
            transition: transform 0.2s;
        }

        .btn-read-more:hover .arrow {
            transform: translateX(4px);
        }

        /* Empty State */
        .empty-state {
            text-align: center;
            padding: 60px 20px;
        }

        .empty-state-icon {
            width: 80px;
            height: 80px;
            margin: 0 auto 20px;
            opacity: 0.3;
        }

        .empty-state h3 {
            font-family: 'Playfair Display', serif;
            font-size: 1.5rem;
            color: var(--text-dark);
            margin-bottom: 8px;
        }

        .empty-state p {
            color: var(--text-light);
        }

        /* Article Detail */
        .article-detail {
            max-width: 800px;
            margin: 0 auto;
        }

        .article-header {
            margin-bottom: 32px;
        }

        .article-header h1 {
            font-family: 'Playfair Display', serif;
            font-size: 2.2rem;
            line-height: 1.2;
            margin-bottom: 16px;
            color: var(--text-dark);
        }

        .article-detail-meta {
            display: flex;
            align-items: center;
            gap: 16px;
            flex-wrap: wrap;
        }

        .detail-author {
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .detail-avatar {
            width: 44px;
            height: 44px;
            background: var(--ocean-blue);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            color: var(--pearl);
            font-weight: 600;
        }

        .detail-author-info {
            display: flex;
            flex-direction: column;
        }

        .detail-author-name {
            font-weight: 600;
            color: var(--text-dark);
        }

        .detail-date {
            font-size: 0.85rem;
            color: var(--text-light);
        }

        .article-featured-image {
            width: 100%;
            height: 400px;
            object-fit: cover;
            border-radius: var(--radius-lg);
            margin-bottom: 32px;
            box-shadow: var(--shadow-lg);
        }

        .article-body {
            background: var(--pearl);
            padding: 40px;
            border-radius: var(--radius-lg);
            box-shadow: var(--shadow-md);
            line-height: 1.8;
            font-size: 1.05rem;
            border: 1px solid rgba(30, 58, 95, 0.06);
        }

        .article-body h1, .article-body h2, .article-body h3 {
            font-family: 'Playfair Display', serif;
            margin: 1.5em 0 0.5em;
        }

        .article-body p {
            margin-bottom: 1em;
        }

        .article-body img {
            max-width: 100%;
            height: auto;
            border-radius: var(--radius-md);
            margin: 1em 0;
        }

        .article-actions {
            display: flex;
            gap: 12px;
            margin-top: 32px;
        }

        .btn-back {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 10px 20px;
            background: var(--pearl);
            color: var(--text-dark);
            border: 2px solid var(--light-blue);
            border-radius: var(--radius-md);
            text-decoration: none;
            font-weight: 500;
            transition: all 0.2s;
            font-family: inherit;
            cursor: pointer;
            font-size: 0.9rem;
        }

        .btn-back:hover {
            border-color: var(--ocean-blue);
            color: var(--ocean-blue);
        }

        /* Form Styles */
        .form-container {
            max-width: 900px;
            margin: 0 auto;
        }

        .form-header {
            margin-bottom: 32px;
        }

        .form-header h1 {
            font-family: 'Playfair Display', serif;
            font-size: 2rem;
            color: var(--text-dark);
            margin-bottom: 8px;
        }

        .form-header p {
            color: var(--text-medium);
        }

        .form-card {
            background: var(--pearl);
            border-radius: var(--radius-lg);
            padding: 40px;
            box-shadow: var(--shadow-lg);
            border: 1px solid rgba(30, 58, 95, 0.06);
        }

        .form-group {
            margin-bottom: 24px;
        }

        .form-label {
            display: block;
            font-weight: 600;
            margin-bottom: 8px;
            color: var(--text-dark);
            font-size: 0.9rem;
        }

        .form-label-required {
            color: var(--coral);
        }

        .form-input, .form-textarea {
            width: 100%;
            padding: 12px 16px;
            border: 2px solid #e2e8f0;
            border-radius: var(--radius-md);
            font-size: 0.95rem;
            font-family: inherit;
            transition: all 0.2s;
            background: var(--pearl);
        }

        .form-input:focus, .form-textarea:focus {
            outline: none;
            border-color: var(--ocean-blue);
            box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.1);
        }

        .form-help {
            font-size: 0.8rem;
            color: var(--text-light);
            margin-top: 6px;
        }

        .form-checkbox-wrapper {
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .form-checkbox {
            width: 20px;
            height: 20px;
            accent-color: var(--ocean-blue);
        }

        .form-actions {
            display: flex;
            gap: 12px;
            margin-top: 32px;
            padding-top: 24px;
            border-top: 1px solid #e2e8f0;
        }

        .btn-primary {
            padding: 12px 32px;
            background: var(--ocean-blue);
            color: var(--pearl);
            border: none;
            border-radius: var(--radius-md);
            font-weight: 600;
            font-size: 0.95rem;
            cursor: pointer;
            transition: all 0.2s;
            font-family: inherit;
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }

        .btn-primary:hover {
            background: var(--wave-blue);
            transform: translateY(-1px);
            box-shadow: 0 4px 12px rgba(37, 99, 235, 0.4);
        }

        .btn-secondary {
            padding: 12px 24px;
            background: var(--pearl);
            color: var(--text-dark);
            border: 2px solid #e2e8f0;
            border-radius: var(--radius-md);
            font-weight: 500;
            font-size: 0.95rem;
            cursor: pointer;
            transition: all 0.2s;
            font-family: inherit;
            text-decoration: none;
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }

        .btn-secondary:hover {
            border-color: var(--ocean-blue);
            color: var(--ocean-blue);
        }

        .btn-danger {
            padding: 12px 24px;
            background: #dc2626;
            color: var(--pearl);
            border: none;
            border-radius: var(--radius-md);
            font-weight: 600;
            font-size: 0.95rem;
            cursor: pointer;
            transition: all 0.2s;
            font-family: inherit;
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }

        .btn-danger:hover {
            background: #b91c1c;
        }

        /* Login Form */
        .login-container {
            max-width: 420px;
            margin: 60px auto;
        }

        .login-card {
            background: var(--pearl);
            border-radius: var(--radius-xl);
            padding: 40px;
            box-shadow: var(--shadow-xl);
            border: 1px solid rgba(30, 58, 95, 0.06);
            text-align: center;
        }

        .login-logo {
            width: 60px;
            height: 60px;
            margin: 0 auto 20px;
        }

        .login-card h2 {
            font-family: 'Playfair Display', serif;
            font-size: 1.75rem;
            margin-bottom: 8px;
        }

        .login-card .subtitle {
            color: var(--text-light);
            margin-bottom: 32px;
            font-size: 0.9rem;
        }

        .login-card .form-group {
            text-align: left;
        }

        /* Delete Confirmation */
        .delete-container {
            max-width: 480px;
            margin: 60px auto;
        }

        .delete-card {
            background: var(--pearl);
            border-radius: var(--radius-xl);
            padding: 40px;
            box-shadow: var(--shadow-xl);
            border: 1px solid rgba(30, 58, 95, 0.06);
            text-align: center;
        }

        .delete-icon {
            width: 60px;
            height: 60px;
            margin: 0 auto 20px;
        }

        .delete-card h2 {
            font-family: 'Playfair Display', serif;
            font-size: 1.5rem;
            margin-bottom: 12px;
        }

        .delete-card p {
            color: var(--text-medium);
            margin-bottom: 24px;
        }

        .delete-card .article-name {
            font-weight: 600;
            color: var(--text-dark);
        }

        /* My Articles Table */
        .my-articles-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 24px;
        }

        .my-articles-header h1 {
            font-family: 'Playfair Display', serif;
            font-size: 1.75rem;
        }

        .articles-table {
            width: 100%;
            background: var(--pearl);
            border-radius: var(--radius-lg);
            overflow: hidden;
            box-shadow: var(--shadow-md);
            border: 1px solid rgba(30, 58, 95, 0.06);
        }

        .articles-table table {
            width: 100%;
            border-collapse: collapse;
        }

        .articles-table th {
            background: var(--navy);
            color: var(--pearl);
            padding: 14px 20px;
            text-align: left;
            font-weight: 600;
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }

        .articles-table td {
            padding: 16px 20px;
            border-bottom: 1px solid #f1f5f9;
            font-size: 0.9rem;
        }

        .articles-table tr:last-child td {
            border-bottom: none;
        }

        .articles-table tr:hover td {
            background: var(--foam);
        }

        .table-actions {
            display: flex;
            gap: 8px;
        }

        .btn-icon {
            padding: 6px 12px;
            border-radius: var(--radius-sm);
            text-decoration: none;
            font-size: 0.8rem;
            font-weight: 500;
            transition: all 0.2s;
            display: inline-flex;
            align-items: center;
            gap: 4px;
            border: none;
            cursor: pointer;
            font-family: inherit;
        }

        .btn-icon-edit {
            background: #eff6ff;
            color: var(--ocean-blue);
        }

        .btn-icon-edit:hover {
            background: var(--ocean-blue);
            color: var(--pearl);
        }

        .btn-icon-delete {
            background: #fef2f2;
            color: #dc2626;
        }

        .btn-icon-delete:hover {
            background: #dc2626;
            color: var(--pearl);
        }

        .btn-icon-view {
            background: #f0fdf4;
            color: var(--seaweed);
        }

        .btn-icon-view:hover {
            background: var(--seaweed);
            color: var(--pearl);
        }

        .status-badge {
            display: inline-flex;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 600;
        }

        .status-published {
            background: #ecfdf5;
            color: var(--seaweed);
        }

        .status-draft {
            background: #fef3c7;
            color: #d97706;
        }

        /* CKEditor overrides for sea theme */
        .django_ckeditor_5 {
            min-height: 300px;
        }

        .ck.ck-editor__main>.ck-editor__editable {
            min-height: 300px;
            background: var(--pearl) !important;
        }

        .ck.ck-toolbar {
            background: var(--foam) !important;
            border-color: #e2e8f0 !important;
        }

        .ck.ck-editor__main>.ck-editor__editable {
            border-color: #e2e8f0 !important;
        }

        .ck.ck-editor__main>.ck-editor__editable.ck-focused {
            border-color: var(--ocean-blue) !important;
            box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.1) !important;
        }

        .ck.ck-editor__main>.ck-editor__editable:not(.ck-focused) {
            border-color: #e2e8f0 !important;
        }

        /* Footer */
        .footer {
            background: var(--deep-ocean);
            color: var(--light-blue);
            padding: 40px 24px;
            margin-top: auto;
        }

        .footer-inner {
            max-width: 1200px;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .footer-brand {
            font-family: 'Playfair Display', serif;
            font-size: 1.2rem;
            color: var(--pearl);
        }

        .footer-links {
            display: flex;
            gap: 24px;
        }

        .footer-links a {
            color: var(--light-blue);
            text-decoration: none;
            font-size: 0.85rem;
            transition: color 0.2s;
        }

        .footer-links a:hover {
            color: var(--pearl);
        }

        /* Responsive */
        @media (max-width: 768px) {
            .header-inner {
                height: auto;
                flex-direction: column;
                padding: 16px;
                gap: 12px;
            }

            .header-nav {
                flex-wrap: wrap;
                justify-content: center;
            }

            .hero {
                padding: 32px 24px;
            }

            .hero h1 {
                font-size: 1.75rem;
            }

            .articles-grid {
                grid-template-columns: 1fr;
            }

            .article-featured-image {
                height: 250px;
            }

            .article-body {
                padding: 24px;
            }

            .form-card {
                padding: 24px;
            }

            .form-actions {
                flex-direction: column;
            }

            .footer-inner {
                flex-direction: column;
                gap: 16px;
                text-align: center;
            }

            .my-articles-header {
                flex-direction: column;
                gap: 16px;
                align-items: flex-start;
            }

            .articles-table {
                overflow-x: auto;
            }
        }

        /* Page Header */
        .page-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 32px;
        }

        .page-header h1 {
            font-family: 'Playfair Display', serif;
            font-size: 1.75rem;
        }

        .breadcrumb {
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 0.85rem;
            color: var(--text-light);
            margin-bottom: 16px;
        }

        .breadcrumb a {
            color: var(--ocean-blue);
            text-decoration: none;
        }

        .breadcrumb a:hover {
            text-decoration: underline;
        }
    </style>
</head>
<body>
    <header class="header">
        <div class="header-inner">
            <a href="{% url 'articles:article_list' %}" class="logo">
                <svg class="logo-icon" viewBox="0 0 40 40" fill="none">
                    <circle cx="20" cy="20" r="18" fill="none" stroke="#60a5fa" stroke-width="2"/>
                    <path d="M8 22c3-3 5-6 12-6s9 3 12 6" stroke="#60a5fa" stroke-width="2" stroke-linecap="round"/>
                    <path d="M8 27c3-2 5-4 12-4s9 2 12 4" stroke="#3b82f6" stroke-width="2" stroke-linecap="round" opacity="0.6"/>
                    <path d="M16 12l4-4 4 4" stroke="#f97316" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                    <path d="M20 8v10" stroke="#f97316" stroke-width="2" stroke-linecap="round"/>
                </svg>
                <div>
                    <div class="logo-text">Морской Вестник</div>
                    <div class="logo-sub">Издание о море и океане</div>
                </div>
            </a>
            <nav class="header-nav">
                <a href="{% url 'articles:article_list' %}" class="nav-link {% if request.resolver_match.url_name == 'article_list' %}active{% endif %}">Статьи</a>
                {% if user.is_authenticated %}
                    <a href="{% url 'articles:my_articles' %}" class="nav-link {% if request.resolver_match.url_name == 'my_articles' %}active{% endif %}">Мои статьи</a>
                    <a href="{% url 'articles:article_create' %}" class="btn-nav-primary">
                        <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                            <path d="M8 3v10M3 8h10" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                        </svg>
                        Написать
                    </a>
                    <div class="user-badge">
                        <div class="user-avatar">{{ user.username|first|upper }}</div>
                        <span>{{ user.username }}</span>
                        <form action="{% url 'articles:logout' %}" method="post" style="display:inline">
                            {% csrf_token %}
                            <button type="submit" class="logout-link" style="background:none;border:none;cursor:pointer;">Выйти</button>
                        </form>
                    </div>
                {% else %}
                    <a href="{% url 'articles:login' %}" class="nav-link">Войти</a>
                {% endif %}
            </nav>
        </div>
    </header>

    {% if messages %}
    <div class="messages">
        {% for message in messages %}
            <div class="message {{ message.tags }}">{{ message }}</div>
        {% endfor %}
    </div>
    {% endif %}

    <main class="main-content">
        {% block content %}{% endblock %}
    </main>

    <footer class="footer">
        <div class="footer-inner">
            <div class="footer-brand">Морской Вестник</div>
            <div class="footer-links">
                <a href="{% url 'articles:article_list' %}">Все статьи</a>
                {% if user.is_authenticated %}
                    <a href="{% url 'articles:article_create' %}">Создать статью</a>
                {% endif %}
            </div>
            <div style="font-size: 0.8rem; opacity: 0.6;">2026</div>
        </div>
    </footer>

    <!-- Wave decoration -->
    <div class="wave-container">
        <svg viewBox="0 0 1440 120" preserveAspectRatio="none">
            <path d="M0,64 C360,120 720,0 1080,64 C1260,96 1380,80 1440,64 L1440,120 L0,120 Z" fill="#e8f0fe" opacity="0.4"/>
        </svg>
        <svg viewBox="0 0 1440 120" preserveAspectRatio="none">
            <path d="M0,80 C240,20 480,100 720,60 C960,20 1200,80 1440,40 L1440,120 L0,120 Z" fill="#bfdbfe" opacity="0.3"/>
        </svg>
    </div>

    {{ form.media.js }}
</body>
</html>
```

```html
<!-- articles/templates/articles/article_list.html -->
{% extends 'articles/base.html' %}
{% block title %}Морской Вестник - Статьи{% endblock %}

{% block content %}
    <div class="hero">
        <h1>Морской Вестник</h1>
        <p>Исследуйте глубины морских историй, навигационных записей и путевых заметок. Каждая статья — это путешествие по волнам знаний.</p>
    </div>

    <form method="get" class="search-bar">
        <input type="text" name="q" value="{{ query }}" placeholder="Поиск статей по заголовку или содержанию..." class="search-input">
        <button type="submit" class="btn-search">Найти</button>
    </form>

    {% if articles %}
        <div class="articles-grid">
            {% for article in articles %}
                <article class="article-card">
                    <div class="article-card-image">
                        {% if article.featured_image %}
                            <img src="{{ article.featured_image.url }}" alt="{{ article.title }}">
                        {% else %}
                            <div class="placeholder-wave">
                                <svg width="80" height="80" viewBox="0 0 80 80" fill="none">
                                    <path d="M10 45c10-12 20-20 30-20s20 8 30 20" stroke="rgba(255,255,255,0.2)" stroke-width="3" stroke-linecap="round"/>
                                    <path d="M10 55c10-8 20-14 30-14s20 6 30 14" stroke="rgba(255,255,255,0.15)" stroke-width="3" stroke-linecap="round"/>
                                    <circle cx="40" cy="30" r="8" stroke="rgba(255,255,255,0.2)" stroke-width="2"/>
                                    <path d="M36 28l4-4 4 4" stroke="rgba(255,255,255,0.3)" stroke-width="2" stroke-linecap="round"/>
                                    <path d="M40 24v8" stroke="rgba(255,255,255,0.3)" stroke-width="2" stroke-linecap="round"/>
                                </svg>
                            </div>
                        {% endif %}
                    </div>
                    <div class="article-card-body">
                        <div class="article-meta">
                            <span class="article-author-badge">
                                <svg width="12" height="12" viewBox="0 0 12 12" fill="none">
                                    <circle cx="6" cy="4" r="3" fill="currentColor"/>
                                    <path d="M1 11c0-3 2-5 5-5s5 2 5 5" fill="currentColor"/>
                                </svg>
                                {{ article.author.username }}
                            </span>
                            <span class="article-date">
                                <svg width="12" height="12" viewBox="0 0 12 12" fill="none">
                                    <rect x="1" y="2" width="10" height="9" rx="1" stroke="currentColor" stroke-width="1.5"/>
                                    <path d="M1 5h10M4 1v2M8 1v2" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>
                                </svg>
                                {{ article.created_at|date:"d M Y" }}
                            </span>
                        </div>
                        <h3><a href="{% url 'articles:article_detail' article.slug %}">{{ article.title }}</a></h3>
                        <p class="article-excerpt">{{ article.get_excerpt }}</p>
                        <a href="{% url 'articles:article_detail' article.slug %}" class="btn-read-more">
                            Читать далее
                            <span class="arrow">&rarr;</span>
                        </a>
                    </div>
                </article>
            {% endfor %}
        </div>
    {% else %}
        <div class="empty-state">
            <div class="empty-state-icon">
                <svg width="80" height="80" viewBox="0 0 80 80" fill="none">
                    <circle cx="40" cy="40" r="35" stroke="#cbd5e1" stroke-width="2"/>
                    <path d="M25 45c10-8 20-12 30-8" stroke="#cbd5e1" stroke-width="2" stroke-linecap="round"/>
                    <path d="M25 52c10-6 20-8 30-4" stroke="#cbd5e1" stroke-width="2" stroke-linecap="round"/>
                    <path d="M35 25l5-5 5 5" stroke="#cbd5e1" stroke-width="2" stroke-linecap="round"/>
                    <path d="M40 20v12" stroke="#cbd5e1" stroke-width="2" stroke-linecap="round"/>
                </svg>
            </div>
            {% if query %}
                <h3>Ничего не найдено</h3>
                <p>По запросу «{{ query }}» статей не обнаружено. Попробуйте изменить запрос.</p>
            {% else %}
                <h3>Статей пока нет</h3>
                <p>Станьте первым автором — напишите свою морскую историю.</p>
            {% endif %}
        </div>
    {% endif %}
{% endblock %}
```

```html
<!-- articles/templates/articles/article_detail.html -->
{% extends 'articles/base.html' %}
{% block title %}{{ article.title }} - Морской Вестник{% endblock %}

{% block content %}
    <div class="article-detail">
        <div class="breadcrumb">
            <a href="{% url 'articles:article_list' %}">Все статьи</a>
            <span>/</span>
            <span>{{ article.title }}</span>
        </div>

        <div class="article-header">
            <h1>{{ article.title }}</h1>
            <div class="article-detail-meta">
                <div class="detail-author">
                    <div class="detail-avatar">{{ article.author.username|first|upper }}</div>
                    <div class="detail-author-info">
                        <span class="detail-author-name">{{ article.author.username }}</span>
                        <span class="detail-date">{{ article.created_at|date:"d F Y, H:i" }}</span>
                    </div>
                </div>
                {% if article.updated_at != article.created_at %}
                    <span class="detail-date">Обновлено: {{ article.updated_at|date:"d F Y, H:i" }}</span>
                {% endif %}
            </div>
        </div>

        {% if article.featured_image %}
            <img src="{{ article.featured_image.url }}" alt="{{ article.title }}" class="article-featured-image">
        {% endif %}

        <div class="article-body">
            {{ article.content|safe }}
        </div>

        <div class="article-actions">
            <a href="{% url 'articles:article_list' %}" class="btn-back">
                <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                    <path d="M10 3L5 8l5 5" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
                К списку статей
            </a>
            {% if user == article.author %}
                <a href="{% url 'articles:article_edit' article.slug %}" class="btn-secondary">
                    <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                        <path d="M11.5 2.5l2 2L5 13H3v-2L11.5 2.5z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>
                    </svg>
                    Редактировать
                </a>
                <a href="{% url 'articles:article_delete' article.slug %}" class="btn-danger">
                    <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                        <path d="M3 4h10M6 4V3a1 1 0 011-1h2a1 1 0 011 1v1M5 4v9a1 1 0 001 1h4a1 1 0 001-1V4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
                    </svg>
                    Удалить
                </a>
            {% endif %}
        </div>
    </div>
{% endblock %}
```

```html
<!-- articles/templates/articles/article_form.html -->
{% extends 'articles/base.html' %}
{% block title %}{% if action == 'create' %}Новая статья{% else %}Редактирование: {{ article.title }}{% endif %} - Морской Вестник{% endblock %}

{% block content %}
    <div class="form-container">
        <div class="breadcrumb">
            <a href="{% url 'articles:article_list' %}">Все статьи</a>
            <span>/</span>
            {% if action == 'create' %}
                <span>Новая статья</span>
            {% else %}
                <a href="{% url 'articles:article_detail' article.slug %}">{{ article.title }}</a>
                <span>/</span>
                <span>Редактирование</span>
            {% endif %}
        </div>

        <div class="form-header">
            <h1>{% if action == 'create' %}Новая статья{% else %}Редактирование статьи{% endif %}</h1>
            <p>{% if action == 'create' %}Создайте новую публикацию для Морского Вестника{% else %}Внесите изменения в вашу статью{% endif %}</p>
        </div>

        <div class="form-card">
            <form method="post" enctype="multipart/form-data">
                {% csrf_token %}

                <div class="form-group">
                    <label class="form-label" for="{{ form.title.id_for_label }}">
                        Заголовок <span class="form-label-required">*</span>
                    </label>
                    {{ form.title }}
                    {% if form.title.errors %}
                        <div style="color: #dc2626; font-size: 0.8rem; margin-top: 4px;">{{ form.title.errors.0 }}</div>
                    {% endif %}
                </div>

                <div class="form-group">
                    <label class="form-label" for="{{ form.slug.id_for_label }}">
                        URL-идентификатор
                    </label>
                    {{ form.slug }}
                    <div class="form-help">Автоматически генерируется из заголовка, если оставить пустым</div>
                    {% if form.slug.errors %}
                        <div style="color: #dc2626; font-size: 0.8rem; margin-top: 4px;">{{ form.slug.errors.0 }}</div>
                    {% endif %}
                </div>

                <div class="form-group">
                    <label class="form-label" for="{{ form.content.id_for_label }}">
                        Содержимое <span class="form-label-required">*</span>
                    </label>
                    {{ form.content }}
                    {% if form.content.errors %}
                        <div style="color: #dc2626; font-size: 0.8rem; margin-top: 4px;">{{ form.content.errors.0 }}</div>
                    {% endif %}
                </div>

                <div class="form-group">
                    <label class="form-label" for="{{ form.featured_image.id_for_label }}">
                        Изображение статьи
                    </label>
                    {{ form.featured_image }}
                    {% if article and article.featured_image %}
                        <div style="margin-top: 8px;">
                            <img src="{{ article.featured_image.url }}" alt="Текущее изображение" style="max-height: 100px; border-radius: 8px;">
                        </div>
                    {% endif %}
                    {% if form.featured_image.errors %}
                        <div style="color: #dc2626; font-size: 0.8rem; margin-top: 4px;">{{ form.featured_image.errors.0 }}</div>
                    {% endif %}
                </div>

                <div class="form-group">
                    <div class="form-checkbox-wrapper">
                        {{ form.is_published }}
                        <label class="form-label" for="{{ form.is_published.id_for_label }}" style="margin-bottom: 0;">
                            Опубликовать статью сразу
                        </label>
                    </div>
                </div>

                <div class="form-actions">
                    <button type="submit" class="btn-primary">
                        {% if action == 'create' %}
                            <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                                <path d="M8 3v10M3 8h10" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                            </svg>
                            Создать статью
                        {% else %}
                            <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                                <path d="M2 14l1-5L12 2l3 3-9 9-4 1z" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>
                            </svg>
                            Сохранить изменения
                        {% endif %}
                    </button>
                    <a href="{% if article %}{% url 'articles:article_detail' article.slug %}{% else %}{% url 'articles:article_list' %}{% endif %}" class="btn-secondary">
                        Отмена
                    </a>
                </div>
            </form>
        </div>
    </div>

    <script>
        // Auto-generate slug from title
        document.addEventListener('DOMContentLoaded', function() {
            const titleInput = document.getElementById('{{ form.title.id_for_label }}');
            const slugInput = document.getElementById('{{ form.slug.id_for_label }}');
            let slugTouched = false;

            if (slugInput) {
                slugInput.addEventListener('input', function() {
                    slugTouched = true;
                });

                titleInput.addEventListener('input', function() {
                    if (!slugTouched) {
                        const slug = titleInput.value
                            .toLowerCase()
                            .replace(/[а-яё]/g, function(m) {
                                var map = {
                                    'а':'a','б':'b','в':'v','г':'g','д':'d','е':'e','ё':'yo','ж':'zh',
                                    'з':'z','и':'i','й':'y','к':'k','л':'l','м':'m','н':'n','о':'o',
                                    'п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f','х':'kh','ц':'ts',
                                    'ч':'ch','ш':'sh','щ':'shch','ъ':'','ы':'y','ь':'','э':'e','ю':'yu','я':'ya'
                                };
                                return map[m] || m;
                            })
                            .replace(/[^a-z0-9\s-]/g, '')
                            .replace(/\s+/g, '-')
                            .replace(/-+/g, '-')
                            .replace(/^-|-$/g, '');
                        slugInput.value = slug;
                    }
                });
            }
        });
    </script>
{% endblock %}
```

```html
<!-- articles/templates/articles/article_confirm_delete.html -->
{% extends 'articles/base.html' %}
{% block title %}Удаление статьи - Морской Вестник{% endblock %}

{% block content %}
    <div class="delete-container">
        <div class="delete-card">
            <div class="delete-icon">
                <svg width="60" height="60" viewBox="0 0 60 60" fill="none">
                    <circle cx="30" cy="30" r="28" fill="#fef2f2" stroke="#fecaca" stroke-width="2"/>
                    <path d="M20 22h20M25 22V19a1 1 0 011-1h8a1 1 0 011 1v3M23 22v18a1 1 0 001 1h12a1 1 0 001-1V22" stroke="#dc2626" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                    <path d="M28 28v8M32 28v8" stroke="#dc2626" stroke-width="2" stroke-linecap="round"/>
                </svg>
            </div>
            <h2>Удалить статью?</h2>
            <p>Вы собираетесь удалить статью <span class="article-name">"{{ article.title }}"</span>. Это действие нельзя отменить.</p>

            <form method="post">
                {% csrf_token %}
                <div style="display: flex; gap: 12px; justify-content: center;">
                    <button type="submit" class="btn-danger">
                        <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                            <path d="M4 4l8 8M12 4l-8 8" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                        </svg>
                        Да, удалить
                    </button>
                    <a href="{% url 'articles:article_detail' article.slug %}" class="btn-secondary">
                        Отмена
                    </a>
                </div>
            </form>
        </div>
    </div>
{% endblock %}
```

```html
<!-- articles/templates/articles/my_articles.html -->
{% extends 'articles/base.html' %}
{% block title %}Мои статьи - Морской Вестник{% endblock %}

{% block content %}
    <div class="my-articles-header">
        <div>
            <h1>Мои статьи</h1>
            <p style="color: var(--text-light); margin-top: 4px;">Управление вашими публикациями</p>
        </div>
        <a href="{% url 'articles:article_create' %}" class="btn-primary">
            <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                <path d="M8 3v10M3 8h10" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
            </svg>
            Новая статья
        </a>
    </div>

    {% if articles %}
        <div class="articles-table">
            <table>
                <thead>
                    <tr>
                        <th>Заголовок</th>
                        <th>Статус</th>
                        <th>Дата создания</th>
                        <th>Действия</th>
                    </tr>
                </thead>
                <tbody>
                    {% for article in articles %}
                        <tr>
                            <td>
                                <a href="{% url 'articles:article_detail' article.slug %}" style="color: var(--text-dark); text-decoration: none; font-weight: 500;">
                                    {{ article.title }}
                                </a>
                            </td>
                            <td>
                                {% if article.is_published %}
                                    <span class="status-badge status-published">Опубликовано</span>
                                {% else %}
                                    <span class="status-badge status-draft">Черновик</span>
                                {% endif %}
                            </td>
                            <td style="color: var(--text-light); font-size: 0.85rem;">
                                {{ article.created_at|date:"d.m.Y H:i" }}
                            </td>
                            <td>
                                <div class="table-actions">
                                    <a href="{% url 'articles:article_detail' article.slug %}" class="btn-icon btn-icon-view">
                                        Просмотр
                                    </a>
                                    <a href="{% url 'articles:article_edit' article.slug %}" class="btn-icon btn-icon-edit">
                                        Изменить
                                    </a>
                                    <a href="{% url 'articles:article_delete' article.slug %}" class="btn-icon btn-icon-delete">
                                        Удалить
                                    </a>
                                </div>
                            </td>
                        </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    {% else %}
        <div class="empty-state">
            <div class="empty-state-icon">
                <svg width="80" height="80" viewBox="0 0 80 80" fill="none">
                    <rect x="15" y="12" width="50" height="56" rx="4" stroke="#cbd5e1" stroke-width="2"/>
                    <path d="M25 28h30M25 36h20M25 44h25" stroke="#cbd5e1" stroke-width="2" stroke-linecap="round"/>
                    <path d="M35 52l5-5 5 5" stroke="#cbd5e1" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                    <path d="M40 47v10" stroke="#cbd5e1" stroke-width="2" stroke-linecap="round"/>
                </svg>
            </div>
            <h3>У вас пока нет статей</h3>
            <p>Создайте свою первую публикацию и поделитесь морскими историями.</p>
            <a href="{% url 'articles:article_create' %}" class="btn-primary" style="margin-top: 24px;">
                <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                    <path d="M8 3v10M3 8h10" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                </svg>
                Создать статью
            </a>
        </div>
    {% endif %}
{% endblock %}
```

```html
<!-- articles/templates/articles/login.html-->
{% extends 'articles/base.html' %}
{% block title %}Вход - Морской Вестник{% endblock %}

{% block content %}
    <div class="login-container">
        <div class="login-card">
            <div class="login-logo">
                <svg viewBox="0 0 60 60" fill="none">
                    <circle cx="30" cy="30" r="28" fill="#1e3a5f"/>
                    <path d="M12 33c5-5 8-10 18-10s13 5 18 10" stroke="#60a5fa" stroke-width="3" stroke-linecap="round"/>
                    <path d="M12 40c5-3 8-6 18-6s13 3 18 6" stroke="#3b82f6" stroke-width="3" stroke-linecap="round" opacity="0.5"/>
                    <path d="M24 18l6-6 6 6" stroke="#f97316" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
                    <path d="M30 12v15" stroke="#f97316" stroke-width="3" stroke-linecap="round"/>
                </svg>
            </div>
            <h2>Вход в систему</h2>
            <p class="subtitle">Войдите, чтобы создавать и редактировать статьи</p>

            <form method="post">
                {% csrf_token %}

                {% if form.non_field_errors %}
                    <div style="background: #fef2f2; color: #dc2626; padding: 12px; border-radius: 8px; margin-bottom: 20px; font-size: 0.85rem;">
                        {{ form.non_field_errors.0 }}
                    </div>
                {% endif %}

                <div class="form-group">
                    <label class="form-label" for="id_username">Имя пользователя</label>
                    <input type="text" name="username" id="id_username" class="form-input" placeholder="Введите имя пользователя" required autofocus>
                </div>

                <div class="form-group">
                    <label class="form-label" for="id_password">Пароль</label>
                    <input type="password" name="password" id="id_password" class="form-input" placeholder="Введите пароль" required>
                </div>

                <button type="submit" class="btn-primary" style="width: 100%; justify-content: center; margin-top: 8px;">
                    <svg width="18" height="18" viewBox="0 0 18 18" fill="none">
                        <path d="M12 9H4M12 9l-3-3M12 9l-3 3" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                        <path d="M5 15h7a2 2 0 002-2V5a2 2 0 00-2-2H5" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                    </svg>
                    Войти
                </button>
            </form>

            <div style="margin-top: 24px; padding-top: 20px; border-top: 1px solid #e2e8f0;">
                <p style="font-size: 0.85rem; color: var(--text-light);">
                    Для демонстрации создайте суперпользователя:
                </p>
                <code style="display: block; margin-top: 8px; padding: 12px; background: var(--foam); border-radius: 8px; font-size: 0.8rem; color: var(--text-medium);">
                    python manage.py createsuperuser
                </code>
            </div>
        </div>
    </div>
{% endblock %}
```