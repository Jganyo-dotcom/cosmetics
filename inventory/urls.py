from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),  # Root of /inventory/ goes to views.index
    path('login/',views.login_user,name='login'),
    path('regster',views.register_user,name='register')
]