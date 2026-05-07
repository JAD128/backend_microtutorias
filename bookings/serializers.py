from rest_framework import serializers

from .models import Booking


class BookingSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source="student.username", read_only=True)
    tutoring_subject = serializers.CharField(source="tutoring.subject.name", read_only=True)

    class Meta:
        model = Booking
        fields = (
            "id",
            "student",
            "student_name",
            "tutoring",
            "tutoring_subject",
            "status",
            "created_at",
        )
        read_only_fields = ("created_at",)

    def validate_student(self, value):
        if not value.is_student:
            raise serializers.ValidationError("El usuario seleccionado debe ser estudiante.")
        return value

    def validate(self, attrs):
        student = attrs.get("student", getattr(self.instance, "student", None))
        tutoring = attrs.get("tutoring", getattr(self.instance, "tutoring", None))

        if student and tutoring and student == tutoring.tutor:
            raise serializers.ValidationError("Un tutor no puede reservar su propia tutoria.")

        return attrs
