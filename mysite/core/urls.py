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
    path('login/', views.LoginView.as_view(), name='login'),   # User login page
    path('signup/', views.signup_view, name='signup'),         # User registration page
    path('logout/', views.logout_view, name='logout'),         # User logout

    # ------------------------------
    # Dashboard & Task Management
    # ------------------------------
    path('dashboard/', views.dashboard, name='dashboard'),     
    path('task/create/', views.create_task, name='create_task'),             
    path('task/<int:pk>/update/', views.update_task, name='update_task'),   
    path('task/<int:pk>/delete/', views.delete_task, name='delete_task'),   
    path('/task/<int:pk>/', views.task_detail, name="task_detail"),
    path("task-completed/<int:pk>/completed-toggle/", views.toggle_complete, name="toggle_complete"),

    # ------------------------------
    # Password Reset Flow (You do not know old one)
    # ------------------------------
    path('password-reset/', views.password_reset_request, name='password_reset'),        
    path('password-reset/done/', views.password_reset_done_view, name='password_reset_done'),  
    path('reset/<uidb64>/<token>/', views.password_reset_confirm_view, name='password_reset_confirm'), 
    path('reset/done/', views.password_reset_complete_view, name='password_reset_complete'),         
    
    # Change Password when you know old one
    path('password-change/', views.change_password, name='password_change'),
    path('password-change/done/', auth_views.PasswordChangeDoneView.as_view(
        template_name='password_change_done.html'
    ), name='password_change_done'),
    
    # User profile
    path("profile/", views.profile_view, name="profile"),
]
