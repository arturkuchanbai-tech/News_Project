from django.conf import settings
from django.db import models


class EntertainmentResult(models.Model):
    TAROT = 'tarot'
    DICE = 'dice'

    RESULT_TYPES = [
        (TAROT, 'Карта Таро'),
        (DICE, 'Виртуальный кубик'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='entertainment_results'
    )
    result_type = models.CharField(
        max_length=20,
        choices=RESULT_TYPES
    )
    result = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user.username} — {self.get_result_type_display()}'