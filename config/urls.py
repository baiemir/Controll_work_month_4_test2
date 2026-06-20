"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from posts.views import home, CreatePostView, PostDetailView, PostUpdateView, my_posts, PostDeleteView
from users.views import register_user, login_user, logout_user

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", home, name="home"),
    path('users/register.html', register_user, name="register"),
    path('users/login.html', login_user, name='login'),
    path('users/logout', logout_user, name="logout"),
    path('posts/create_post', CreatePostView.as_view(), name="create"),
    path('posts/<int:pk>', PostDetailView.as_view(), name="post_detail"),
    path('posts/<int:pk>/edit/', PostUpdateView.as_view(), name='edit_post'),
    path('posts/my_posts', my_posts, name="my_posts"),
    path('posts/<int:pk>/delete', PostDeleteView.as_view(), name="delete")
    


]
