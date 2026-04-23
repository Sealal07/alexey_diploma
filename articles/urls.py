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
