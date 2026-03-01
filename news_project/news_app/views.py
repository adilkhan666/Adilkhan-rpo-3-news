from django.shortcuts import render, get_object_or_404
from .models import Category, Post, ADV
import logging

logger = logging.getLogger(__name__)

def home_page(request):
    hot_posts = Post.objects.all().order_by('-created_at')[:4]
    posts = Post.objects.all().order_by('?')
    advs = ADV.objects.order_by('created_at')[:4]
    context = {
        'hot_posts': hot_posts,
        'posts': posts,
        'advs': advs,
    }
    return render(request, "index.html", context)

def all_news_page(request):
    posts = Post.objects.all().order_by('-created_at')
    advs = ADV.objects.order_by('created_at')[:4]
    context = {
        'posts': posts,
        'advs': advs,
    }
    return render(request, "all-news.html", context)

def news_by_category(request, pk):
    category = get_object_or_404(Category, pk=pk)
    posts = Post.objects.filter(category=category).order_by('-created_at')
    advs = ADV.objects.order_by('?')[:2]
    context = {
        'category': category,
        'posts': posts,
        'advs': advs,
    }
    return render(request, "news-by-category.html", context)


def search_page(request):
    advs = ADV.objects.order_by('?')[:2]
    return render(request, "search.html", {'advs': advs})

def search_results(request):
    query = request.GET.get('q', '').strip() 
    results = []
    advs = ADV.objects.order_by('?')[:2]

    query_lower = query.lower()
    all_posts = Post.objects.all()
    
    results = [p for p in all_posts 
                if query_lower in p.title.lower() 
                or query_lower in p.description.lower()]
    
    context = {
    'query': query,
    'results': results,  
    'advs': advs,
    }
    return render(request, "search-results.html", context)

def read_news_page(request, pk):
    post = get_object_or_404(Post, pk=pk)
    recommended_posts = Post.objects.filter(category=post.category).order_by('?')[:3]
    advs = ADV.objects.order_by('?')[:2]
    context = {
        'post': post,
        'recommended_posts': recommended_posts,
        'advs': advs,
    }
    return render(request, "read-news.html", context)