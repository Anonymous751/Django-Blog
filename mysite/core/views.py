from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from .forms import SignUp, EmailLoginForm, TaskForm, ProfileForm, CommentForm
from django.contrib.auth import login as auth_login, authenticate, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import PasswordResetForm, SetPasswordForm, PasswordChangeForm
from django.contrib.auth import update_session_auth_hash

from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes
from django.template.loader import render_to_string
from django.urls import reverse
from .models import Task, Tag, Like
from django.core.paginator import Paginator


# Get the custom user model
User = get_user_model()



# ------------------------
# Base / Home view
# ------------------------
def base1(request):
    """Render the base homepage."""
    tasks = Task.objects.filter(user=request.user) if request.user.is_authenticated else []
    
    floating_circles = [
        {"size": 8, "top": 5, "left": 20, "duration": 5, "color": "bg-purple-400"},
        {"size": 10, "top": 30, "left": 70, "duration": 6, "color": "bg-green-400"},
        {"size": 6, "top": 60, "left": 30, "duration": 4, "color": "bg-red-400"},
        {"size": 4, "top": 30, "left": 50, "duration": 7, "color": "bg-yellow-400"},
    ]
    
    return render(request, "base1.html", {
        "tasks": tasks,
        "floating_circles": floating_circles
    })

# ------------------------
# Login View (Class-Based)
# ------------------------
class LoginView(View):
    """Render login form and handle authentication using EmailLoginForm."""

    def get(self, request):
        """Display empty login form."""
        form = EmailLoginForm()
        return render(request, "login.html", {"form": form})

    def post(self, request):
        """Handle login form submission."""
        form = EmailLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get("email")
            password = form.cleaned_data.get("password")

            # Authenticate user (for custom USERNAME_FIELD=email)
            user = authenticate(request, username=email, password=password)
            if user is not None:
                auth_login(request, user)  # log the user in
                return redirect("dashboard")
            messages.error(request, "Invalid email or password.")

        # Render form again if invalid
        return render(request, "login.html", {"form": form})


# ------------------------
# Signup View
# ------------------------
def signup_view(request):
    """Handle user signup with form validation."""
    if request.method == "POST":
        form = SignUp(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully. Please log in.")
            return redirect('login')
    else:
        form = SignUp()
    return render(request, 'signup.html', {'form': form})


# ------------------------
# Dashboard View
# ------------------------
@login_required
def dashboard(request):
    """Display tasks and allow adding new tasks with tags."""
    all_tags = Tag.objects.all()  # For filter checkboxes
    selected_tags = request.GET.getlist('tag')  # Get selected tags from GET request

    # Filter tasks by selected tags
    tasks = Task.objects.filter(user=request.user).order_by('-created_At')
    if selected_tags:
        tasks = tasks.filter(tags__name__in=selected_tags).distinct()

    # Pagination: 6 tasks per page
    paginator = Paginator(tasks, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Handle POST for adding new task
    

    context = {
        'tasks': page_obj,          # Pass paginated tasks
        'all_tags': all_tags,
        'selected_tags': selected_tags,  # pass selected tags to template
    }

    return render(request, "dashboard.html", context)

#--------------------------------
#- Create View 
#--------------------------------
@login_required
def create_task(request):
    all_tags = Tag.objects.all()  # fetch all available tags

    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        selected_tags = request.POST.getlist("tags")

        if title and description:
            task = Task.objects.create(
                user=request.user,
                title=title,
                description=description
            )
            if selected_tags:
                task.tags.set(selected_tags)  # ManyToMany relation
            return redirect("dashboard")

    return render(request, "create_task.html", {"all_tags": all_tags})
                

#--------------------------------
# Task_detail view
#-----------------------
@login_required
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    comment_form = CommentForm()
    return render(request, 'task_detail.html', {'task': task, 'comment_form': comment_form})

#--------------------------------
# Complete- Not Completed view
#-----------------------
@login_required
def toggle_complete(request, pk):
    task = get_object_or_404(Task, pk=pk , user=request.user)
    if request.method == "POST":
        task.completed = not task.completed
        task.save()    
    return redirect('dashboard')


# ------------------------
# Update Task View
# ------------------------
def update_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            task = form.save(commit=False)
            task.save()
            form.save_m2m()  # save tags
            messages.success(request, "Task updated successfully!")
            return redirect('dashboard')
    else:
        form = TaskForm(instance=task)

    all_tags = Tag.objects.all()  # <-- must pass all tags
    return render(request, 'update_task.html', {
        'form': form,
        'all_tags': all_tags
    })

# ------------------------
# Delete Task View
# ------------------------
@login_required
def delete_task(request, pk):
    """
    Delete a task.
    - GET: show confirmation page
    - POST: delete task
    """
    task = get_object_or_404(Task, pk=pk, user=request.user)

    if request.method == "POST":
        task.delete()
        return redirect('dashboard')

    return render(request, 'delete_task.html', {'task': task})


# ------------------------
# Logout View
# ------------------------
def logout_view(request):
    """Log out the user and redirect to homepage."""
    auth_logout(request)
    return redirect("base1")



# ------------------------
# Password Change View
# ------------------------
@login_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()  # Save new password
            update_session_auth_hash(request, user)  # Keep user logged in
            messages.success(request, 'Your password was successfully updated!')
            return redirect('password_change_done')
        else:
            messages.error(request, 'Please correct the error below.')
    else:
        form = PasswordChangeForm(user=request.user)
    return render(request, 'change_password.html', {'form': form})

# ------------------------
# Password Reset Request View
# ------------------------
def password_reset_request(request):
    """
    Step 1: Show form to enter email.
    If valid, generate uid & token, build reset URL, and print/log it.
    Generic message avoids exposing which emails exist.
    """
    if request.method == "POST":
        form = PasswordResetForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]

            # Find users with this email (case-insensitive)
            users = User.objects.filter(email__iexact=email)
            for user in users:
                uid = urlsafe_base64_encode(force_bytes(user.pk))
                token = default_token_generator.make_token(user)
                relative = reverse('password_reset_confirm', kwargs={'uidb64': uid, 'token': token})
                reset_url = request.build_absolute_uri(relative)

                # Render email template (text) and log
                message = render_to_string("password_reset_email.txt", {
                    'user': user,
                    'uid': uid,
                    'token': token,
                })
                print(f"[RESET] Email content:\n{message}")
                print(f"[RESET] For user: {user.username}")
                print(f"UID: {uid}")
                print(f"TOKEN: {token}")
                print(f"RESET URL: {reset_url}\n")

            # Always show generic success message
            messages.success(request, "If an account with that email exists, instructions will be sent.")
            return redirect('password_reset_done')
    else:
        form = PasswordResetForm()

    return render(request, "password_reset_form.html", {"form": form})


# ------------------------
# Password Reset Done View
# ------------------------
def password_reset_done_view(request):
    """Show page telling user to check email."""
    return render(request, "password_reset_done.html")


# ------------------------
# Password Reset Confirm View
# ------------------------
def password_reset_confirm_view(request, uidb64, token):
    """
    Step 2: User clicks the reset link.
    - Decode UID, validate token
    - Show SetPasswordForm
    """
    try:
        uid = urlsafe_base64_decode(uidb64).decode()
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and default_token_generator.check_token(user, token):
        if request.method == "POST":
            form = SetPasswordForm(user, request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, "Password reset successful. You can now log in.")
                return redirect('password_reset_complete')
        else:
            form = SetPasswordForm(user)

        return render(request, "password_reset_confirm.html", {"form": form})
    else:
        messages.error(request, "The password reset link is invalid or expired.")
        return redirect('password_reset')


# ------------------------
# Password Reset Complete View
# ------------------------
def password_reset_complete_view(request):
    """Show final confirmation after successful password reset."""
    return render(request, "password_reset_complete.html")


#-------------------------------
# Profile View 
#-------------------------------
@login_required
def profile_view(request):
    """
    View to display and update the logged-in user's profile.
    """
    user = request.user

    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('profile')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = ProfileForm(instance=user)  # GET request: populate form with user data

    return render(request, "profile.html", {'form': form})


#-----------------------------------
#------ Add Comments --------------
#-----------------------------------
@login_required
def add_comment(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user
            comment.task = task
            comment.save()
            messages.success(request, "Comment added successfully!")
    return redirect('task_detail', pk=task.pk)

#-----------------------------------
#------ Toggle Likes --------------
#-----------------------------------

@login_required
def toggle_like(request, pk):
    task = get_object_or_404(Task, pk=pk)
    like, created = Like.objects.get_or_create(task=task, user=request.user)
    if not created:
        like.delete()  # Unlike
    return redirect('task_detail', pk=task.pk)