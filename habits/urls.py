from django.urls import path, include
from rest_framework.routers import DefaultRouter
from habits.views import HabitViewSet, HabitHistoryViewSet
router = DefaultRouter()

router.register('habits', HabitViewSet, basename='habit')
router.register('history', HabitHistoryViewSet, basename='habit-history')

urlpatterns = [
    path('', include(router.urls)),
]