from rest_framework import permissions, viewsets

from .models import TutoringAd
from .serializers import TutoringAdSerializer


class TutoringAdViewSet(viewsets.ModelViewSet):
    queryset = TutoringAd.objects.select_related("tutor", "subject").all().order_by("available_date")
    serializer_class = TutoringAdSerializer
    permission_classes = [permissions.AllowAny]
