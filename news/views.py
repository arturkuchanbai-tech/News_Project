from django.db.models import Case, When, IntegerField

from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from news.models import NewsArticle, NewsFeedback
from news.serializers import NewsArticleSerializer
from news.services import fetch_news


class NewsListView(generics.ListAPIView):
    serializer_class = NewsArticleSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        profile = getattr(user, 'profile', None)
        interests = profile.interests if profile else []

        queryset = NewsArticle.objects.all()

        # Сначала новости, совпадающие с интересами.
        if interests:
            conditions = []

            for interest in interests:
                conditions.append(
                    When(
                        title__icontains=interest,
                        then=1
                    )
                )
                conditions.append(
                    When(
                        description__icontains=interest,
                        then=1
                    )
                )

            queryset = queryset.annotate(
                interest_score=Case(
                    *conditions,
                    default=0,
                    output_field=IntegerField()
                )
            ).order_by('-interest_score', '-published_at')

        return queryset.exclude(
            feedback__user=user,
            feedback__rating=NewsFeedback.NOT_INTERESTED
        ).distinct()


class NewsRefreshView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        profile = getattr(request.user, 'profile', None)
        interests = profile.interests if profile else []

        query = ' OR '.join(interests[:5]) if interests else 'новости Кыргызстан'

        saved_count = fetch_news(query)

        if saved_count == 0:
            return Response({
                'message': 'Новые новости не загружены. Возможно, источник временно недоступен.',
                'saved_count': 0,
            })

        return Response({
            'message': 'Новости успешно обновлены',
            'saved_count': saved_count,
        })


class NewsFeedbackView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, article_id):
        rating = request.data.get('rating')

        if rating not in [1, -1, '1', '-1']:
            return Response(
                {'error': 'rating должен быть 1 или -1'},
                status=status.HTTP_400_BAD_REQUEST
            )

        article = generics.get_object_or_404(
            NewsArticle,
            id=article_id
        )

        feedback, created = NewsFeedback.objects.update_or_create(
            user=request.user,
            article=article,
            defaults={'rating': int(rating)}
        )

        return Response({
            'message': 'Оценка сохранена',
            'rating': feedback.rating,
        })