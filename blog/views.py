from django.shortcuts import render
from .models import Post
from .forms import UserCreationForm

# Create your views here.
def home(request):
    posts = Post.objects.all()
    context = {'posts' : posts}
    return render(request, 'home.html', context)

def register(request):
    form = UserCreationForm()
    context = {'form': form}
    return render(request, 'register.html', context)