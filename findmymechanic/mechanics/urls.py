from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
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

path('reset/<uidb64>/<token>/', 
         auth_views.PasswordResetConfirmView.as_view(
             template_name='mechanics/reset_password_form.html'
         ), 
         name='reset_password_confirm'),

#   path('password-reset/', 
#          auth_views.PasswordResetView.as_view(
#              template_name='mechanics/password_reset.html'
#          ), 
#          name='password_reset'),

#     path('password-reset/done/', 
#          auth_views.PasswordResetDoneView.as_view(
#              template_name='mechanics/password_reset_done.html'
#          ), 
#          name='password_reset_done'),

#     path('password-reset-confirm/<uidb64>/<token>/',
#          auth_views.PasswordResetConfirmView.as_view(
#              template_name='mechanics/password_reset_confirm.html'
#          ),
#          name='password_reset_confirm'),

#     path('password-reset-complete/',
#          auth_views.PasswordResetCompleteView.as_view(
#              template_name='mechanics/password_reset_complete.html'
#          ),
#          name='password_reset_complete'),

]
