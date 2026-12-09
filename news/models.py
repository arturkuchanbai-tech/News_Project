from django.conf import settings
from django.db import models


class NewsArticle(models.Model):
    title = models.CharField(max_length=500)
    description = models.TextField(blank=True)
    source = models.CharField(max_length=200)
    url = models.URLField(max_length=1000, unique=True)
    published_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-published_at', '-created_at']

    def __str__(self):
        return self.title


class NewsFeedback(models.Model):
    INTERESTED = 1
    NOT_INTERESTED = -1

    RATING_CHOICES = [
        (INTERESTED, 'Интересно'),
        (NOT_INTERESTED, 'Не интересно'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='news_feedback'
    )
    article = models.ForeignKey(
        NewsArticle,
        on_delete=models.CASCADE,
        related_name='feedback'
    )
    rating = models.SmallIntegerField(choices=RATING_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'article'],
                name='unique_user_news_feedback'
            )
        ]

    def __str__(self):
        return f'{self.user.username}: {self.article.title}'