from django import forms
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from django.utils.html import format_html
from .models import Profile


class ProfileForm(forms.ModelForm):
    """
    Custom form for the Profile model to handle avatar logic.
    Ensures default avatar isn't deleted and resets to default if cleared.
    """
    class Meta:
        model = Profile
        fields = "__all__"

    def save(self, commit=True):
        instance = super().save(commit=False)
        default_avatar = "avatars/default.png"
        avatar_field = self.cleaned_data.get("avatar")

        if avatar_field is False:  # "Clear" checkbox clicked
            if instance.avatar and instance.avatar.name != default_avatar:
                instance.avatar.delete(save=False)
            instance.avatar = default_avatar

        if commit:
            instance.save()
        return instance


class ProfileInline(admin.StackedInline):
    """
    Inline admin for Profile model to appear within User admin.
    Shows a preview of the avatar above the field.
    """
    model = Profile
    form = ProfileForm
    can_delete = False
    verbose_name_plural = "Profile"
    fields = ("avatar_preview", "avatar")
    readonly_fields = ("avatar_preview",)

    def avatar_preview(self, obj):
        default_avatar = "avatars/default.png"
        if obj and obj.avatar:
            return format_html(
                '<img src="{}" style="width:80px; height:80px; border-radius:50%; object-fit:cover;">',
                obj.avatar.url,
            )
        return format_html(
            '<img src="/media/{}" style="width:80px; height:80px; border-radius:50%; object-fit:cover;">',
            default_avatar,
        )

    avatar_preview.short_description = "Current Avatar"


class UserAdmin(BaseUserAdmin):
    """
    Custom User admin that includes the Profile inline.
    """
    inlines = (ProfileInline,)


# Replace default User admin with custom one
admin.site.unregister(User)
admin.site.register(User, UserAdmin)
