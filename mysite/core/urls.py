from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    # ------------------------------
    # Home / Landing Page
    # ------------------------------
    path('', views.base1, name='base1'),

    # ------------------------------
    # Authentication
    # ------------------------------
    path('login/', views.LoginView.as_view(), name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),

    # ------------------------------
    # Dashboard & Task Management
    # ------------------------------
    path('dashboard/', views.dashboard, name='dashboard'),
    path('task/create/', views.create_task, name='create_task'),
    path('task/<int:pk>/update/', views.update_task, name='update_task'),
    path('task/<int:pk>/delete/', views.delete_task, name='delete_task'),
    path('task/<int:pk>/', views.task_detail, name="task_detail"),
    path('task/<int:pk>/completed-toggle/', views.toggle_complete, name="toggle_complete"),

    # ------------------------------
    # Like & Comment
    # ------------------------------
    path('task/<int:pk>/comment/', views.add_comment, name='add_comment'),
    path('task/<int:pk>/like/', views.toggle_like, name='toggle_like'),

    # ------------------------------
    # Password Reset
    # ------------------------------
    path('password-reset/', views.password_reset_request, name='password_reset'),
    path('password-reset/done/', views.password_reset_done_view, name='password_reset_done'),
    path('reset/<uidb64>/<token>/', views.password_reset_confirm_view, name='password_reset_confirm'),
    path('reset/done/', views.password_reset_complete_view, name='password_reset_complete'),

    # ------------------------------
    # Change Password
    # ------------------------------
    path('password-change/', views.change_password, name='password_change'),
    path('password-change/done/', auth_views.PasswordChangeDoneView.as_view(
        template_name='password_change_done.html'
    ), name='password_change_done'),

    # ------------------------------
    # User Profile
    # ------------------------------
    path("profile/", views.profile_view, name="profile"),
]
