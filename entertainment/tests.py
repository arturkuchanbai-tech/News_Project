from datetime import date

from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status

from users.models import Profile
from entertainment.models import EntertainmentResult


class EntertainmentTests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="TestPassword123!"
        )

        self.profile, _ = Profile.objects.get_or_create(
            user=self.user,
            defaults={
                "birth_date": date(2000, 5, 15),
                "interests": ["Python"]
            }
        )

        self.client.force_authenticate(user=self.user)

    def test_get_horoscope(self):
        response = self.client.get(
            "/api/v1/entertainment/horoscope/"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_tarot(self):
        response = self.client.post(
            "/api/v1/entertainment/tarot/"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(
            EntertainmentResult.objects.filter(
                user=self.user,
                result_type="TAROT"
            ).exists()
        )

    def test_roll_dice(self):
        response = self.client.post(
            "/api/v1/entertainment/dice/"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(
            EntertainmentResult.objects.filter(
                user=self.user,
                result_type="DICE"
            ).exists()
        )