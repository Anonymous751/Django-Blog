from django.contrib.auth.backends import ModelBackend
from .models import CustomUser

class EmailBackend(ModelBackend):
    def authenticate(self, email=None, password=None):
        # Make sure email and password are provided
        if email is None or password is None:
            return None
        
        try:
            user = CustomUser.objects.get(email=email)
        except CustomUser.DoesNotExist:
            return None
        
        # Check password only if user exists
        if user.check_password(password):
            return user
        
        return None
