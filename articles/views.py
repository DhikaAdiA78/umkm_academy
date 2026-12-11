from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Article

def home(request):
    latest_articles = Article.objects.all()[:3]
    return render(request, 'articles/home.html', {
        'latest_articles': latest_articles
    })

def article_list(request):
    query = request.GET.get('q', '')
    category = request.GET.get('category', '')
    articles = Article.objects.all()

    if query:
        articles = articles.filter(
            Q(title__icontains=query) | Q(summary__icontains=query)
        )
    if category:
        articles = articles.filter(category=category)

    return render(request, 'articles/article_list.html', {
        'articles': articles,
        'query': query,
        'selected_category': category,
    })

def article_detail(request, pk):
    article = get_object_or_404(Article, pk=pk)
    related_articles = Article.objects.exclude(pk=pk)[:3]
    return render(request, 'articles/article_detail.html', {
        'article': article,
        'related_articles': related_articles,
    })