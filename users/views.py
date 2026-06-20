from django.shortcuts import render, redirect
from users.form import UseForm
import uuid
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.db.utils import IntegrityError
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import AuthenticationForm
from django.urls import reverse_lazy
# Create your views here.


def register_user(request):
    if request.method == "POST":
        # 1. ОБЯЗАТЕЛЬНО передаем request.POST, чтобы поймать данные из формы!
        form = UseForm(request.POST) 
        
        if form.is_valid():
            # 2. Исправляем синтаксис получения данных (квадратные скобки)
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            
            # Генерируем уникальный случайный username, раз мы регистрируем по email
            random_username = email.replace('@', '_')
            
            try:
                # 3. Создаем пользователя в БД (Django сам захэширует пароль!)
                user = User.objects.create_user(
                    username=random_username, # Имя пользователя в системе
                    email=email,              # Почта
                    password=password         # Пароль
                )
                
                # 4. Авторизуем сессию и перекидываем на главную
                login(request, user)
                return redirect('/')
                
            except IntegrityError:
                form.add_error("email", "Пользователь с таким email уже существует!")
    else:
        # Если запрос GET — создаем пустую форму для отображения
        form = UseForm()
        
    return render(request, "users/register.html", {"form": form})


def login_user(request):
    if request.user.is_authenticated:
        return redirect('/')
    error = None
    if request.method == "POST":
        email_input = request.POST.get('email') # забираем email из HTML-поля name="email"
        password_input = request.POST.get('password') # забираем пароль из name="password"
        
        try:
            # 1. Сначала ищем реального пользователя по его Email в базе
            user_obj = User.objects.get(email=email_input)
            
            # 2. Так как в аутентификацию нужно передавать username, передаем туда найденный UUID
            user = authenticate(request, username=user_obj.username, password=password_input)
            
            if user is not None:
                login(request, user)
                return redirect('/') # Железный редирект на главную
            else:
                error = "Неверный пароль!"
        except User.DoesNotExist:
            error = "Пользователь с таким Email не найден!"
            
    return render(request, "users/login.html", {"error": error})

def logout_user(request):
    logout(request)
    return redirect('/')