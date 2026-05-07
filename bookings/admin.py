from django.contrib import admin

from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("id", "student", "tutoring", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("student__username", "tutoring__subject__name")
