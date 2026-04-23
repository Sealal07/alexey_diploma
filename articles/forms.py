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