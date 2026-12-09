from datetime import date

from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status

from habits.models import Habit, HabitCompletion


class HabitTests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="TestPassword123!"
        )
        self.client.force_authenticate(user=self.user)

    def test_create_habit(self):
        response = self.client.post(
            "/api/v1/habits/",
            {"title": "Читать книгу", "description": "30 минут в день"},
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(
            Habit.objects.filter(user=self.user, title="Читать книгу").exists()
        )

    def test_user_sees_only_own_habits(self):
        another_user = User.objects.create_user(
            username="another",
            password="TestPassword123!"
        )

        Habit.objects.create(user=another_user, title="Чужая привычка")

        Habit.objects.create(user=self.user, title="Моя привычка")

        response = self.client.get("/api/v1/habits/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["title"], "Моя привычка")

    def test_complete_habit(self):
        habit = Habit.objects.create(
            user=self.user,
            title="Зарядка"
        )

        response = self.client.post(
            f"/api/v1/habits/{habit.id}/complete/"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(
            HabitCompletion.objects.filter(
                habit=habit,
                date=date.today()
            ).exists()
        )