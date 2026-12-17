from django.db import models


class GymMember(models.Model):
    MEMBERSHIP_TYPES = [
        ("Personal Trainer", "Personal Trainer"),
        ("Without Personal Trainer", "Without Personal Trainer"),
        ("Cardio", "Cardio"),
    ]

    name = models.CharField(max_length=150)
    age = models.IntegerField()
    city = models.CharField(max_length=100)
    membership_type = models.CharField(
        max_length=50,
        choices=MEMBERSHIP_TYPES,
    )

    def __str__(self):
        return self.name
