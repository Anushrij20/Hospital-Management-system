from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("signup/", views.signup, name="signup"),
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),
    path("book/", views.book_appointment, name="book"),
    path("doctor/dashboard/", views.doctor_dashboard, name="doctor_dashboard"),
]