from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Task

# ----------------------------
# Custom User Admin
# ----------------------------
class CustomUserAdmin(UserAdmin):
    # Convert to list, add new fieldset, convert back to tuple
    fieldsets = list(UserAdmin.fieldsets) + [
        ("Profile Info", {"fields": ("profile_picture",)}),
    ]
    
    add_fieldsets = list(UserAdmin.add_fieldsets) + [
        ("Profile Info", {"fields": ("profile_picture",)}),
    ]
    
    list_display = ("username", "email", "is_staff", "profile_picture")  # show in list view

# ----------------------------
# Register models
# ----------------------------
admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Task)
