from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status

from news.models import NewsArticle, NewsFeedback


class NewsTests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="TestPassword123!"
        )
        self.client.force_authenticate(user=self.user)

        self.article = NewsArticle.objects.create(
            title="Новости Python",
            description="Новости о разработке на Python",
            source="Test Source",
            url="https://example.com/python-news"
        )

    def test_get_news(self):
        response = self.client.get("/api/v1/news/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(len(response.data) >= 1)

    def test_user_can_hide_news(self):
        response = self.client.post(
            f"/api/v1/news/{self.article.id}/feedback/",
            {"rating": -1},
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(
            NewsFeedback.objects.filter(
                user=self.user,
                article=self.article,
                rating=-1
            ).exists()
        )

    def test_user_sees_only_news_without_negative_feedback(self):
        NewsFeedback.objects.create(
            user=self.user,
            article=self.article,
            rating=-1
        )

        response = self.client.get("/api/v1/news/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 0)