from django.urls import path

from entertainment.views import (
    HoroscopeView,
    TarotView,
    DiceView,
    EntertainmentHistoryView,
)

urlpatterns = [
    path('horoscope/', HoroscopeView.as_view(), name='horoscope'),
    path('tarot/', TarotView.as_view(), name='tarot'),
    path('dice/', DiceView.as_view(), name='dice'),
    path('history/', EntertainmentHistoryView.as_view(), name='entertainment-history'),
]