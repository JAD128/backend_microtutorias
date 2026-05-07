from rest_framework import serializers

from .models import TutoringAd


class TutoringAdSerializer(serializers.ModelSerializer):
    tutor_name = serializers.CharField(source="tutor.username", read_only=True)
    subject_name = serializers.CharField(source="subject.name", read_only=True)

    class Meta:
        model = TutoringAd
        fields = (
            "id",
            "tutor",
            "tutor_name",
            "subject",
            "subject_name",
            "description",
            "price_per_hour",
            "available_date",
        )

    def validate_price_per_hour(self, value):
        if value <= 0:
            raise serializers.ValidationError("El precio por hora debe ser mayor que cero.")
        return value

    def validate_tutor(self, value):
        if not value.is_tutor:
            raise serializers.ValidationError("El usuario seleccionado debe ser tutor.")
        return value
