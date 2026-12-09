from django.contrib import admin

from .models import EntertainmentResult


@admin.register(EntertainmentResult)
class EntertainmentResultAdmin(admin.ModelAdmin):
    list_display = (
        'user',
        'result_type',
        'result',
        'created_at',
    )
    list_filter = ('result_type', 'created_at')
    search_fields = ('user__username', 'result')