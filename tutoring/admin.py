from django.contrib import admin

from .models import TutoringAd


@admin.register(TutoringAd)
class TutoringAdAdmin(admin.ModelAdmin):
    list_display = ("id", "tutor", "subject", "price_per_hour", "available_date")
    list_filter = ("subject", "available_date")
    search_fields = ("tutor__username", "subject__name", "description")
