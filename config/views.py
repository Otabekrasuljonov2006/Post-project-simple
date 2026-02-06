from django.shortcuts import render, redirect
from posts.models import *
from django.contrib.auth.decorators import login_required

def all_posts(request):
    all_posts = Post.objects.all().order_by('-created_at')
    context = {
        'all_posts': all_posts 
    }
    return render(request, 'all_posts.html', context)
