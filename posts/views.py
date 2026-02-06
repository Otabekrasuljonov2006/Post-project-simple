from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from . models import Post
from django.shortcuts import get_object_or_404
# Create your views here.

@login_required
def create_post(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('contnet')
        Post.objects.create(title = title, content = content, user = request.user)
        return redirect('my_posts')
    return render(request, 'posts/create_post.html')
def update_post(request, id):
    if request.method == 'POST':
        post = get_object_or_404(Post, pk = id, user = request.user)
        post.title = request.POST.get('title')
        post.content = request.POST.get('content')
        post.save()
        return redirect('my_posts')
    return render(request, 'posts/update_post.html')
def delete_post(request, id):
    post = get_object_or_404(Post, pk = id, user = request.user)
    post.delete()
    return redirect('my_posts')
def my_posts(request):
    posts = request.user.posts
    context = {
        'posts':posts
    }
    return render(request, 'posts/my_posts.html', context)


