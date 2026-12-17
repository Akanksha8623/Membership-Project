from django.test import TestCase
from django.urls import reverse

from .models import GymMember


class GymMemberModelTest(TestCase):
    def setUp(self):
        self.member = GymMember.objects.create(
            name="Alex Morgan",
            age=29,
            city="Toronto",
            membership_type="Cardio",
        )

    def test_name(self):
        self.assertEqual(self.member.name, "Alex Morgan")

    def test_age(self):
        self.assertEqual(self.member.age, 29)

    def test_city(self):
        self.assertEqual(self.member.city, "Toronto")

    def test_membership_type(self):
        self.assertEqual(self.member.membership_type, "Cardio")
        self.assertEqual(
            GymMember._meta.get_field("membership_type").choices,
            [
                ("Personal Trainer", "Personal Trainer"),
                ("Without Personal Trainer", "Without Personal Trainer"),
                ("Cardio", "Cardio"),
            ],
        )


class GymMemberViewsAndApiTest(TestCase):
    def test_member_list_displays_membership(self):
        GymMember.objects.create(
            name="Alex Morgan",
            age=29,
            city="Toronto",
            membership_type="Cardio",
        )

        response = self.client.get(reverse("member_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Alex Morgan")
        self.assertContains(response, "Cardio")

    def test_api_creates_member_and_renders_choices(self):
        response = self.client.post(
            reverse("gymmember-list"),
            {
                "name": "Sam Lee",
                "age": 31,
                "city": "Vancouver",
                "membership_type": "Personal Trainer",
            },
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["membership_type"], "Personal Trainer")
        self.assertTrue(GymMember.objects.filter(name="Sam Lee").exists())
