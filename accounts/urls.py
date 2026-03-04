from django.urls import path
from . import views
from .views import registro


urlpatterns = [
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),
    path('registro/', registro, name='registro'),
]