from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout


# Create your views here.
def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        conf_pas = request.POST.get('conf_pas')
        if not username or not password or not conf_pas:
            return HttpResponse('Hey, qaysidir maydon bosh')
        if password!=conf_pas:
            return HttpResponse('Parollar togri kelmayapti')
        if User.objects.filter(username = username).exists():
            return HttpResponse('Bunday nomga ega foydalanuvchi allaqachon bor')
        User.objects.create_user(username = username, password = password)
        return redirect('login')
    return render(request, 'accounts/register.html')
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        if not username or not password:
            return HttpResponse('Biror maydon bosh')
        user = authenticate(request, username = username, password = password)
        if user is None:
            return HttpResponse('Kechirasiz, bunday malumotga ega user yoq')
        login(request, user)
        return redirect('my_posts')
    return render(request, 'accounts/login.html')
def logout_view(request):
    logout(request)
    return redirect('login')


