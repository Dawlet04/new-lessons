
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .models import Course, Category, Teacher, Users

# def home(request):
#     popular_courses = Course.objects.filter(is_published=True).order_by('-created_at')[:6]
#     categories = Category.objects.all()
#     top_teachers = Teacher.objects.all()[:4]
    
#     context = {
#         'popular_courses': popular_courses,
#         'categories': categories,
#         'top_teachers': top_teachers,
#     }
    
#     return render(request, 'home.html', context)


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        phone_num = request.POST.get('phone_num')
        
        # Проверки
        if password != password2:
            messages.error(request, 'Пароли не совпадают!')
            return redirect('register')
        
        if Users.objects.filter(username=username).exists():
            messages.error(request, 'Имя пользователя уже занято!')
            return redirect('register')
        
        if Users.objects.filter(email=email).exists():
            messages.error(request, 'Email уже зарегистрирован!')
            return redirect('register')
        

        user = Users.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
            phone_num=phone_num,
            role='student'
        )
        
        messages.success(request, 'Регистрация прошла успешно! Теперь войдите в систему.')
        return redirect('login')
    
    return render(request, 'register.html')


def login_view(request):
    """Вход в систему"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Добро пожаловать, {user.first_name or user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Неверное имя пользователя или пароль!')
            return redirect('login')
    
    return render(request, 'login.html')


def logout_view(request):
    """Выход из системы"""
    logout(request)
    messages.success(request, 'Вы вышли из системы.')
    return redirect('home')


def courses(request):
    return render(request, 'courses.html')

def teachers(request):
    return render(request, 'teachers.html')

def about(request):
    return render(request, 'about.html')

def profile(request):
    return render(request, 'profile.html')

