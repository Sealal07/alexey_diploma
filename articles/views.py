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