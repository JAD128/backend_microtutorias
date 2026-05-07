"""
URL configuration for microtutorias project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from bookings.views import BookingViewSet
from subjects.views import SubjectViewSet
from tutoring.views import TutoringAdViewSet
from users.views import UserViewSet

router = DefaultRouter()
router.register("users", UserViewSet, basename="users")
router.register("subjects", SubjectViewSet, basename="subjects")
router.register("tutoring-ads", TutoringAdViewSet, basename="tutoring-ads")
router.register("bookings", BookingViewSet, basename="bookings")


def api_home(request):
    return JsonResponse(
        {
            "message": "API Microtutorias funcionando.",
            "endpoints": {
                "api_root": "/api/",
                "users": "/api/users/",
                "subjects": "/api/subjects/",
                "tutoring_ads": "/api/tutoring-ads/",
                "bookings": "/api/bookings/",
                "token": "/api/token/",
                "token_refresh": "/api/token/refresh/",
                "admin": "/admin/",
            },
        }
    )

urlpatterns = [
    path("", api_home, name="api_home"),
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]
