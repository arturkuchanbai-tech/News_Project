from django.urls import path

from news.views import (
    NewsListView,
    NewsRefreshView,
    NewsFeedbackView,
)

urlpatterns = [
    path('', NewsListView.as_view(), name='news-list'),
    path('refresh/', NewsRefreshView.as_view(), name='news-refresh'),
    path(
        '<int:article_id>/feedback/',
        NewsFeedbackView.as_view(),
        name='news-feedback'
    ),
]
