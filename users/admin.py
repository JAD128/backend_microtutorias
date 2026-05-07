from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("Roles", {"fields": ("is_tutor", "is_student")}),
    )
    list_display = ("username", "email", "is_tutor", "is_student", "is_staff")
