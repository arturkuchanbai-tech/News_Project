from rest_framework import serializers
from calendar_app.models import Event

class EventSerializer(serializers.ModelSerializer):

    class Meta:
        model = Event
        fields = (
            'id',
            'title',
            'description',
            'date',
            'start_time',
            'end_time',
            'created_at',
        )
        read_only_fields = ('id', 'created_at')

    def validate(self, attrs):
        start_time = attrs.get(
            'start_time',
            getattr(self.instance, 'start_time', None)
        )
        end_time = attrs.get(
            'end_time',
            getattr(self.instance, 'end_time', None)
        )

        if start_time and end_time and end_time <= start_time:
            raise serializers.ValidationError(
                'Время окончания должно быть позже времени начала.'
            )

        return attrs
