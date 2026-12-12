from django.shortcuts import render, redirect
from .models import Post
from .forms import UserCreationForm

# Create your views here.
def home(request):
    posts = Post.objects.all()
    context = {'posts' : posts}
    return render(request, 'home.html', context)

def register(request):
    form = UserCreationForm()
    if request.method == 'GET':
        context = {'form': form}
        return render(request, 'register.html', context)
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        user = form.save()
        return redirect('home')
