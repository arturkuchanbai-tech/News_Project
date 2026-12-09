from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    birth_date = models.DateField(
        null=True,
        blank=True,
        verbose_name='Дата рождения'
    )

    interests = models.JSONField(
        default=list,
        blank=True,
        verbose_name='Интересы'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f'Профиль {self.user.username}'

    @property
    def age(self):
        if not self.birth_date:
            return None

        from datetime import date

        today = date.today()

        return (
            today.year - self.birth_date.year
            - (
                (today.month, today.day)
                < (self.birth_date.month, self.birth_date.day)
            )
        )

    @property
    def zodiac_sign(self):
        if not self.birth_date:
            return None

        month = self.birth_date.month
        day = self.birth_date.day
        signs = [
            ((1, 20), 'Козерог'),
            ((2, 19), 'Водолей'),
            ((3, 21), 'Рыбы'),
            ((4, 20), 'Овен'),
            ((5, 21), 'Телец'),
            ((6, 21), 'Близнецы'),
            ((7, 23), 'Рак'),
            ((8, 23), 'Лев'),
            ((9, 23), 'Дева'),
            ((10, 23), 'Весы'),
            ((11, 22), 'Скорпион'),
            ((12, 22), 'Стрелец'),
        ]

        if month == 12 and day >= 22:
            return 'Козерог'

        for (sign_month, sign_day), sign in signs:
            if (month, day) < (sign_month, sign_day):
                return signs[signs.index(((sign_month, sign_day), sign)) - 1][1]

        return 'Козерог'