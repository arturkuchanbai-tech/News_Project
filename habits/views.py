from datetime import date
from django.shortcuts import get_object_or_404
from rest_framework import generics, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from habits.models import Habit, HabitCompletion
from habits.serializers import HabitSerializer, HabitCompletionSerializer

class HabitViewSet(viewsets.ModelViewSet):
    serializer_class = HabitSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Habit.objects.filter(user=self.request.user)

    def get_serializer_context(self):
        context = super().get_serializer_context()

        selected_date = self.request.query_params.get('date')

        try:
            context['selected_date'] = (
                date.fromisoformat(selected_date)
                if selected_date else date.today()
            )
        except ValueError:
            context['selected_date'] = date.today()

        return context

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        habit = self.get_object()

        selected_date = request.data.get('date')

        try:
            completion_date = (
                date.fromisoformat(selected_date)
                if selected_date else date.today()
            )
        except ValueError:
            return Response(
                {'error': 'Неверный формат даты. Используйте YYYY-MM-DD.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        completion, created = HabitCompletion.objects.get_or_create(
            habit=habit,
            date=completion_date
        )

        if not created:
            completion.delete()
            return Response({
                'message': 'Отметка выполнения отменена',
                'is_completed': False
            })

        return Response({
            'message': 'Привычка выполнена!',
            'is_completed': True
        }, status=status.HTTP_201_CREATED)


class HabitHistoryViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = HabitCompletionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = HabitCompletion.objects.filter(
            habit__user=self.request.user
        )

        selected_date = self.request.query_params.get('date')

        if selected_date:
            try:
                selected_date = date.fromisoformat(selected_date)
            except ValueError:
                return queryset.none()

            queryset = queryset.filter(date=selected_date)

        return queryset