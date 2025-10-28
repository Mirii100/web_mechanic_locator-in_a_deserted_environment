from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('find/', views.find_mechanics, name='find_mechanics'),
     path('', views.index, name='index'),
     path('error/', views.error_404, name='error'),
    path('about/', views.about, name='about'),
    path('booking/', views.booking, name='booking'),
    path('contact/', views.contact, name='contact'),
    path('service/', views.service, name='service'),
    path('team/', views.team, name='team'),
    path('testimonial/', views.testimonial, name='testimonial'),
     path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('forgot-password/', views.forgot_password_view, name='forgot_password'),
    path('logout/', views.logout_view, name='logout'),



]
