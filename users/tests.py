from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status


class UserTests(APITestCase):

    def test_user_registration(self):
        """Проверяем регистрацию пользователя."""

        data = {
            "username": "testuser",
            "email": "test@example.com",
            "password": "TestPassword123!"
        }

        response = self.client.post(
            "/api/v1/users/register/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(User.objects.filter(username="testuser").exists())

    def test_user_login(self):
        """Проверяем вход пользователя."""

        User.objects.create_user(
            username="testuser",
            password="TestPassword123!"
        )

        response = self.client.post(
            "/api/v1/users/login/",
            {
                "username": "testuser",
                "password": "TestPassword123!"
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("token", response.data)

    def test_profile_requires_authentication(self):
        """Проверяем защиту профиля."""

        response = self.client.get("/api/v1/users/profile/")

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )