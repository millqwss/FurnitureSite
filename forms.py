from django import forms
from .models import Comment
from .models import Blog

class FeedbackForm(forms.Form):
    name = forms.CharField(
        label='Ваше имя',
        max_length=50,           
        min_length=2,            
        required=True,          
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите ваше имя'})
    )
    
    email = forms.EmailField(
        label='Email',
        required=True,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'example@mail.ru'})
    )
    
    RATING_CHOICES = [
        ('5', 'Отлично'),
        ('4', 'Хорошо'),
        ('3', 'Удовлетворительно'),
        ('2', 'Плохо'),
        ('1', 'Ужасно'),
    ]
    rating = forms.ChoiceField(
        label='Оцените наш сайт',
        choices=RATING_CHOICES,
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'}),
        required=True
    )
    
    INTERESTS_CHOICES = [
        ('catalog', 'Каталог мебели'),
        ('delivery', 'Доставка'),
        ('quality', 'Качество товаров'),
        ('price', 'Цены'),
        ('support', 'Поддержка'),
    ]
    interests = forms.MultipleChoiceField(
        label='Что вам понравилось больше всего? (можно выбрать несколько)',
        choices=INTERESTS_CHOICES,
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'form-check-input'}),
        required=False      
    )
 
    VISIT_CHOICES = [
        ('first', 'Впервые'),
        ('sometimes', 'Иногда'),
        ('often', 'Часто'),
        ('daily', 'Каждый день'),
    ]
    visit_frequency = forms.ChoiceField(
        label='Как часто вы посещаете наш сайт?',
        choices=VISIT_CHOICES,
        widget=forms.Select(attrs={'class': 'form-select'}),
        required=True
    )
    
    suggestions = forms.CharField(
        label='Ваши пожелания и замечания',
        required=False,         
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 5,
            'placeholder': 'Напишите ваши пожелания...'
        })
    )

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
        labels = {'text': 'Комментарий'}
        widgets = {
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Напишите ваш комментарий...'})
        }

class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ('title', 'description', 'content', 'image')
        labels = {
            'title': 'Заголовок статьи',
            'description': 'Краткое содержание',
            'content': 'Полное содержание',
            'image': 'Изображение для статьи',
        }
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 10}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
        }
