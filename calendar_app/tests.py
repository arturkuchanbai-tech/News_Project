from datetime import date, time

from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status

from calendar_app.models import Event


class EventTests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="TestPassword123!"
        )
        self.client.force_authenticate(user=self.user)

    def test_create_event(self):
        response = self.client.post(
            "/api/v1/calendar/events/",
            {
                "title": "Встреча",
                "description": "Рабочая встреча",
                "date": date.today().isoformat(),
                "start_time": "10:00",
                "end_time": "11:00"
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(
            Event.objects.filter(user=self.user, title="Встреча").exists()
        )

    def test_user_sees_only_own_events(self):
        another_user = User.objects.create_user(
            username="another",
            password="TestPassword123!"
        )

        Event.objects.create(
            user=another_user,
            title="Чужое событие",
            date=date.today()
        )

        Event.objects.create(
            user=self.user,
            title="Моё событие",
            date=date.today()
        )

        response = self.client.get("/api/v1/calendar/events/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["title"], "Моё событие")

    def test_invalid_event_time(self):
        response = self.client.post(
            "/api/v1/calendar/events/",
            {
                "title": "Неверная встреча",
                "date": date.today().isoformat(),
                "start_time": "12:00",
                "end_time": "10:00"
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)