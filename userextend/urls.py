from django.urls import path
from userextend import views
from userextend.forms import LoginForm

urlpatterns = [
    path('create_user/', views.UserCreateView.as_view(), name='create-user'),
    path("login/", views.LoginView.as_view(form_class=LoginForm), name="login"),
    
]
