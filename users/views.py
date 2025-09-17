from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse, reverse_lazy
from django.contrib.auth.views import PasswordChangeView

from .forms import (
    UserUpdateForm,
    ProfileUpdateForm,
    CustomUserCreationForm,
    CustomAuthenticationForm,
    CustomPasswordChangeForm,
)
from .models import Profile


def register(request):
    """
    User registration view.
    Handles 'next' redirect if provided.
    """
    next_url = request.GET.get("next") or request.POST.get("next")

    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_staff = False  # Prevent admin access
            user.save()
            messages.success(request, "Account created successfully. Please log in.")

            return redirect(f"{reverse('login')}?next={next_url}") if next_url else redirect("login")
    else:
        form = CustomUserCreationForm()

    return render(request, "users/register.html", {"form": form, "next": next_url})


def login_view(request):
    """
    User login view using CustomAuthenticationForm (Bootstrap styled).
    Handles 'next' redirect if provided.
    """
    next_url = request.GET.get("next") or request.POST.get("next")

    if request.method == "POST":
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect(next_url) if next_url else redirect("account")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = CustomAuthenticationForm()

    return render(request, "users/login.html", {"form": form, "next": next_url})


def logout_view(request):
    """Log the user out and redirect to login page."""
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect("login")


@login_required
def account(request):
    """
    Account/profile view.
    Handles:
      - Updating user info
      - Updating profile avatar
      - Removing avatar
    """
    profile = request.user.profile

    if request.method == "POST":
        if "remove_avatar" in request.POST:
            if profile.avatar and profile.avatar.name != "avatars/default.png":
                profile.avatar.delete(save=False)  # delete file only if not default
            profile.avatar = "avatars/default.png"
            profile.save()
            messages.success(request, "Your avatar has been reset to default.")
            return redirect("account")

        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, "Your account has been updated.")
            return redirect("account")
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=profile)

    return render(
        request,
        "users/account.html",
        {"user_form": user_form, "profile_form": profile_form},
    )


class CustomPasswordChangeView(PasswordChangeView):
    """
    Custom password change view using Bootstrap styled form.
    Shows success message and redirects to account page.
    """
    form_class = CustomPasswordChangeForm
    template_name = "users/password_change.html"
    success_url = reverse_lazy("account")

    def form_valid(self, form):
        self.request.session.modified = True
        messages.success(self.request, "Your password has been changed successfully.")
        return super().form_valid(form)
