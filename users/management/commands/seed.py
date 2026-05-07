from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from bookings.models import Booking
from subjects.models import Subject
from tutoring.models import TutoringAd


class Command(BaseCommand):
    help = "Puebla la base de datos con datos de prueba para Postman."

    def handle(self, *args, **options):
        tutors = [
            {
                "username": "tutor_mateo",
                "first_name": "Mateo",
                "last_name": "Rojas",
                "email": "mateo.tutor@example.com",
            },
            {
                "username": "tutora_lina",
                "first_name": "Lina",
                "last_name": "Gomez",
                "email": "lina.tutora@example.com",
            },
        ]
        students = [
            {
                "username": "estudiante_ana",
                "first_name": "Ana",
                "last_name": "Torres",
                "email": "ana.estudiante@example.com",
            },
            {
                "username": "estudiante_carlos",
                "first_name": "Carlos",
                "last_name": "Mejia",
                "email": "carlos.estudiante@example.com",
            },
        ]

        tutor_users = [self._user(data, is_tutor=True, is_student=False) for data in tutors]
        student_users = [self._user(data, is_tutor=False, is_student=True) for data in students]

        subjects = [Subject.objects.get_or_create(name=name)[0] for name in ["Matematicas", "Fisica", "Programacion", "Ingles"]]

        ads_data = [
            (tutor_users[0], subjects[0], "Algebra, funciones y preparacion para parciales.", Decimal("35000.00"), 1),
            (tutor_users[0], subjects[2], "Python basico, estructuras de datos y ejercicios guiados.", Decimal("45000.00"), 2),
            (tutor_users[1], subjects[1], "Cinematica, dinamica y solucion paso a paso.", Decimal("40000.00"), 3),
            (tutor_users[1], subjects[3], "Conversacion, gramatica y preparacion de exposiciones.", Decimal("30000.00"), 4),
        ]

        ads = []
        for tutor, subject, description, price, days in ads_data:
            ad, _ = TutoringAd.objects.update_or_create(
                tutor=tutor,
                subject=subject,
                description=description,
                defaults={
                    "price_per_hour": price,
                    "available_date": timezone.now() + timedelta(days=days),
                },
            )
            ads.append(ad)

        Booking.objects.get_or_create(student=student_users[0], tutoring=ads[0])
        Booking.objects.get_or_create(student=student_users[1], tutoring=ads[2], defaults={"status": "ACCEPTED"})

        self.stdout.write(self.style.SUCCESS("Datos de prueba creados correctamente."))
        self.stdout.write("Usuarios de prueba: tutor_mateo / tutora_lina / estudiante_ana / estudiante_carlos")
        self.stdout.write("Password para todos: Password123")

    def _user(self, data, is_tutor, is_student):
        User = get_user_model()
        user, created = User.objects.get_or_create(
            username=data["username"],
            defaults={**data, "is_tutor": is_tutor, "is_student": is_student},
        )
        if created:
            user.set_password("Password123")
            user.save()
            return user

        updated = False
        for field, value in data.items():
            if getattr(user, field) != value:
                setattr(user, field, value)
                updated = True
        if user.is_tutor != is_tutor or user.is_student != is_student:
            user.is_tutor = is_tutor
            user.is_student = is_student
            updated = True
        if updated:
            user.save()
        return user
