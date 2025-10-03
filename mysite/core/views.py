from django.shortcuts import render, redirect
from django.views import View
from .forms import SignUp, EmailLoginForm
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required

# Create your views here.
def base(request):
    return render(request, "base1.html")

class LoginView(View):
    def get(self, request, *args, **kwargs):
        return render(request, "login.html")
    
def SignUpView(request):
    if request.method == "POST":
        form = SignUp(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/dashboard')
        
    else:
        form= SignUp()
    return render(request, 'signup.html', {'form':form})


class EmailLoginView(View):
    def get(self, request, *args, **kwargs):
        form = EmailLoginView()
        return render(request, "login.html", {"form": form})
    
    def post(self, request, *args, **kwargs):
        form = EmailLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get("email")
            password= form.cleaned_data.get("password")
            user = authenticate(email = email, password=password)
            if user is not None:
                login(request, user)
                return redirect("dashboard")
            return render(request, "login.html", {"form":form, "error": "Invalid email or password"})
  
@login_required
def dashboard(request):
    return render(request, "dashboard.html")          
            
def logout_view(request):
    logout(request)  # logs out the user
    return redirect("base")  # redirect to login page
