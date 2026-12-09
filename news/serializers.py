from rest_framework import serializers

from news.models import NewsArticle, NewsFeedback


class NewsArticleSerializer(serializers.ModelSerializer):
    user_rating = serializers.SerializerMethodField()
    recommendation_reason = serializers.SerializerMethodField()

    class Meta:
        model = NewsArticle
        fields = (
            'id',
            'title',
            'description',
            'source',
            'url',
            'published_at',
            'user_rating',
            'recommendation_reason',
        )

    def get_user_rating(self, obj):
        user = self.context['request'].user

        feedback = NewsFeedback.objects.filter(
            user=user,
            article=obj
        ).first()

        return feedback.rating if feedback else None

    def get_recommendation_reason(self, obj):
        user = self.context['request'].user

        profile = getattr(user, 'profile', None)

        if not profile:
            return 'Популярная новость'

        interests = profile.interests or []

        matching = [
            interest for interest in interests
            if interest.lower() in (
                obj.title + ' ' + obj.description
            ).lower()
        ]

        if matching:
            return f'Совпадает с вашим интересом: {", ".join(matching)}'

        return 'Рекомендовано на основе вашей подборки'