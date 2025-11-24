from django.urls import path
from . import views
from django.contrib.auth import views as auth_views  # For login/logout

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='blog/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('create-post/', views.create_post, name='create_post'),
]