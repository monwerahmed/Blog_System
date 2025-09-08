from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('login/', auth_views.LoginView.as_view(template_name='Blog/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(template_name='Blog/logout.html'), name='logout'),
    path('signup/', views.signup_view, name='signup'),
    path('create-post/', views.create_post, name='create_post'),
]
