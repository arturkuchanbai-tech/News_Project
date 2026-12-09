from rest_framework import serializers

from entertainment.models import EntertainmentResult


class EntertainmentResultSerializer(serializers.ModelSerializer):

    class Meta:
        model = EntertainmentResult
        fields = (
            'id',
            'result_type',
            'result',
            'description',
            'created_at',
        )
        read_only_fields = fields