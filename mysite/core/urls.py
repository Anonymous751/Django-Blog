
from django.urls import path
from . import views
urlpatterns = [

    path('base/', views.base, name="base" ),
    path("login/", views.EmailLoginView.as_view(), name="login"),
    path("signup/", views.SignUpView, name="signup"),
     path("dashboard/", views.dashboard, name="dashboard"),
     path("logout/", views.logout_view, name="logout"),
]
