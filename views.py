from django.shortcuts import render
from .forms import FeedbackForm 
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from datetime import datetime
from .models import Blog
from .models import Blog, Comment
from .forms import CommentForm
from .forms import BlogForm

def home(request):
    return render(request, 'app/index.html')

def resources(request):
    return render(request, 'app/resources.html')

def feedback(request):
    context = {}
    
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        
        if form.is_valid():
            cleaned_data = form.cleaned_data
            
            interests_map = {
                'catalog': 'Каталог мебели',
                'delivery': 'Доставка',
                'quality': 'Качество товаров',
                'price': 'Цены',
                'support': 'Поддержка',
            }
            
            translated_interests = []
            for interest in cleaned_data.get('interests', []):
                translated_interests.append(interests_map.get(interest, interest))
            cleaned_data['interests_display'] = translated_interests
            
            rating_map = {
                '5': 'Отлично',
                '4': 'Хорошо',
                '3': 'Удовлетворительно',
                '2': 'Плохо',
                '1': 'Ужасно',
            }
            cleaned_data['rating_display'] = rating_map.get(cleaned_data.get('rating', ''), '')
            
            visit_map = {
                'first': 'Впервые',
                'sometimes': 'Иногда',
                'often': 'Часто',
                'daily': 'Каждый день',
            }
            cleaned_data['visit_display'] = visit_map.get(cleaned_data.get('visit_frequency', ''), '')
            
            context['form_data'] = cleaned_data
            context['form_submitted'] = True
            context['thank_you'] = True
            
            return render(request, 'app/feedback.html', context)
        else:
            context['form'] = form
            context['form_submitted'] = False
            return render(request, 'app/feedback.html', context)
    else:
        form = FeedbackForm()
        context['form'] = form
        context['form_submitted'] = False
        return render(request, 'app/feedback.html', context)
    
def registration(request):
    """Страница регистрации нового пользователя"""
    
    if request.method == "POST":
        regform = UserCreationForm(request.POST)
        
        if regform.is_valid():
            regform.save()
            return redirect('home')
        else:
            
            return render(request, 'app/registration.html', {
                'regform': regform,
                'year': datetime.now().year,
            })
    else:
        regform = UserCreationForm()
    
    return render(request, 'app/registration.html', {
        'regform': regform,
        'year': datetime.now().year,
    })

def blog(request):
    """Страница со списком статей блога"""
    
     
    posts = Blog.objects.all().order_by('-posted')
    
    return render(request, 'app/blog.html', {
        'title': 'Блог',
        'posts': posts,
        'year': datetime.now().year,
    })

def blogpost(request, parametr):
    """Страница отдельной статьи блога с комментариями"""
    
    post = Blog.objects.get(id=parametr)
    
    comments = Comment.objects.filter(post=parametr).order_by('-date')
    
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.author = request.user
            comment.date = datetime.now()
            comment.post = post
            comment.save()
            return redirect('blogpost', parametr=post.id)
    else:
        form = CommentForm()
    
    return render(request, 'app/blogpost.html', {
        'post': post,
        'comments': comments,
        'form': form,
        'year': datetime.now().year,
    })

def newpost(request):
    if request.user.is_superuser:
        if request.method == "POST":
            form = BlogForm(request.POST, request.FILES)
            if form.is_valid():
                post = form.save(commit=False)
                post.author = request.user
                post.save()
                return redirect('blog')
        else:
            form = BlogForm()
        return render(request, 'app/newpost.html', {'form': form, 'year': datetime.now().year})
    else:
        return redirect('home')

def videopost(request):
    return render(request, 'app/videopost.html', {'year': datetime.now().year})