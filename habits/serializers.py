from rest_framework import serializers
from habits.models import Habit, HabitCompletion

class HabitSerializer(serializers.ModelSerializer):
    is_completed = serializers.SerializerMethodField()

    class Meta:
        model = Habit
        fields = (
            'id',
            'title',
            'description',
            'created_at',
            'is_completed',
        )
        read_only_fields = ('id', 'created_at', 'is_completed')

    def get_is_completed(self, obj):
        selected_date = self.context.get('selected_date')

        if not selected_date:
            return False

        return obj.completions.filter(date=selected_date).exists()


class HabitCompletionSerializer(serializers.ModelSerializer):
    habit_title = serializers.CharField(
        source='habit.title',
        read_only=True
    )

    class Meta:
        model = HabitCompletion
        fields = (
            'id',
            'habit',
            'habit_title',
            'date',
            'completed_at',
        )
        read_only_fields = ('id', 'completed_at', 'habit_title')