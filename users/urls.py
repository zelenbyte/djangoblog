from django.urls import path
from .views import register, login_view, logout_view, account, CustomPasswordChangeView

# ✅ User-related URL patterns
urlpatterns = [
    path("register/", register, name="register"),  # User registration
    path("login/", login_view, name="login"),      # User login
    path("logout/", logout_view, name="logout"),   # User logout
    path("account/", account, name="account"),     # User account/profile page
    path(
        "password_change/", 
        CustomPasswordChangeView.as_view(), 
        name="password_change"
    ),  # Password change page
]
