from django.shortcuts import render, redirect
from django.http import HttpRequest
from posts.models import Post, Comment
from django.contrib.auth import authenticate
from django.views.generic import ListView, DetailView, DeleteView, CreateView, UpdateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator # Импортируем пагинатор
from django.db.models import Q  # Импортируем Q для сложного поиска
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin



# Create your views here.

def home(request):
    all_posts = Post.objects.all().order_by("-create_at")
    # 1. Получаем поисковый запрос из ссылки (например, /?search=python)
    search_query = request.GET.get('search', '')

    # 2. Базовый запрос: берем все посты от новых к старым
    post_list = Post.objects.all().order_by('-create_at')

    # 3. Если пользователь что-то ввел в поиск — фильтруем список
    if search_query:
        post_list = post_list.filter(
            Q(title__icontains=search_query) | Q(content__icontains=search_query)
        )
        # __icontains означает "искать совпадение без учета регистра букв"
    # Настраиваем пагинатор: передаем список постов и количество на одной странице (например, 5)
    paginator = Paginator(all_posts, 5) 
    
    # Получаем текущий номер страницы из URL-адреса (например, /?page=2)
    page_number = request.GET.get('page')
    
    # Получаем посты конкретно для этой страницы
    all_posts = paginator.get_page(page_number)

    return render(request, "home.html", {"all_posts": all_posts})#, context={"posts": all_post})


class CreatePostView(CreateView):
    model = Post                          # С какой моделью работаем
    #form_class = PostForm()
    fields = ['title', 'content']         # Какие поля показывать в форме
    template_name = 'posts/create_post.html' # Путь к HTML-шаблону

    def form_valid(self, form):
        form.instance.user = self.request.user # Привязываем автора
        return super().form_valid(form)

class PostDetailView(DetailView):
    model = Post
    fields = ['title', 'content']
    template_name = 'posts/post_detail.html'
    context_object_name = 'post'

class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    fields = ['title', 'content']
    template_name = 'posts/create_post.html'
    success_url = reverse_lazy('home')

    # Проверка: является ли текущий пользователь автором поста?
    def test_func(self):
        post = self.get_object()
        return self.request.user == post.user

@login_required
def my_posts(request):
    posts = Post.objects.filter(user=request.user)

    return render(
        request,
        "posts/my_posts.html",
        {"posts": posts}
    )

from django.views.generic import DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .models import Post

class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    template_name = 'posts/delete.html' # Шаблон-подтверждение
    success_url = reverse_lazy('home')               # Куда перекинуть после удаления

    # Проверка: удалять может только автор поста
    def test_func(self):
        post = self.get_object()
        return self.request.user == post.user
    
    # Этот метод передает пустую форму комментария в HTML-шаблон
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comment'] = Comment()
        return context

    # Этот метод обрабатывает отправку формы (нажатие кнопки "Отправить")
    def post(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login') # Если не залогинен — отправляем авторизоваться
            
        self.object = self.get_object() # Получаем текущий пост
        form = Comment(request.POST)
        
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = self.object   # Привязываем комментарий к этому посту
            comment.user = request.user  # Привязываем к текущему пользователю
            comment.save()               # Сохраняем в БД
            return redirect('post_detail', pk=self.object.pk) # Перезагружаем страницу
            
        return self.get(request, *args, **kwargs)