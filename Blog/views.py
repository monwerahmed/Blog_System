from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import BlogPost

def home_view(request):
    posts = BlogPost.objects.all().order_by('-created_at')
    return render(request, 'Blog/home.html', {'posts': posts})

@login_required
def create_post(request):
    if request.method == 'POST':
        title = request.POST['title']
        content = request.POST['content']
        BlogPost.objects.create(title=title, content=content, author=request.user)
        return redirect('home')
    return render(request, 'Blog/create_post.html')

from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from django.contrib.auth import login

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Automatically log in the user
            return redirect('home')  # or your homepage URL name
    else:
        form = UserCreationForm()
    return render(request, 'Blog/sign_up.html', {'form': form})
