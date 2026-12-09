from datetime import date
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from calendar_app.models import Event
from calendar_app.serializers import EventSerializer

class EventViewSet(viewsets.ModelViewSet):
    serializer_class = EventSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Event.objects.filter(user=self.request.user)

        selected_date = self.request.query_params.get('date')
        month = self.request.query_params.get('month')
        year = self.request.query_params.get('year')

        if selected_date:
            try:
                selected_date = date.fromisoformat(selected_date)
                queryset = queryset.filter(date=selected_date)
            except ValueError:
                return queryset.none()

        if month and year:
            try:
                month = int(month)
                year = int(year)

                if not 1 <= month <= 12 or year < 1:
                    return queryset.none()

                queryset = queryset.filter(
                    date__month=month,
                    date__year=year
                )
            except ValueError:
                return queryset.none()

        return queryset

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)