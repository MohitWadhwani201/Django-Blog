from django.urls import path
from student import views

urlpatterns = [
    path('', views.blog, name='home'),   # homepage

    path('users/', views.all_data, name='all_data'),

    path('blog/', views.blog, name='blog'),
    path('create/', views.getstarted, name='getstarted'),

    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),

    path('success/', views.success, name='success'),
]