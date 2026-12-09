from datetime import date

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from entertainment.models import EntertainmentResult
from entertainment.serializers import EntertainmentResultSerializer
from entertainment.services import get_tarot_card, roll_dice, get_horoscope


class HoroscopeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        selected_date = request.query_params.get('date')

        if selected_date:
            try:
                selected_date = date.fromisoformat(selected_date)
            except ValueError:
                return Response(
                    {'error': 'Используйте формат даты YYYY-MM-DD'},
                    status=400
                )
        else:
            selected_date = date.today()

        profile = getattr(request.user, 'profile', None)

        if not profile or not profile.birth_date:
            return Response(
                {'error': 'Сначала укажите дату рождения в профиле'},
                status=400
            )

        horoscope = get_horoscope(
            profile.zodiac_sign,
            selected_date
        )

        return Response(horoscope)


class TarotView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        card = get_tarot_card()

        result = EntertainmentResult.objects.create(
            user=request.user,
            result_type=EntertainmentResult.TAROT,
            result=card['name'],
            description=card['description']
        )

        return Response(
            EntertainmentResultSerializer(result).data,
            status=201
        )


class DiceView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        number = roll_dice()

        result = EntertainmentResult.objects.create(
            user=request.user,
            result_type=EntertainmentResult.DICE,
            result=str(number),
            description=f'На кубике выпало число {number}.'
        )

        return Response(
            EntertainmentResultSerializer(result).data,
            status=201
        )


class EntertainmentHistoryView(generics.ListAPIView):
    serializer_class = EntertainmentResultSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return EntertainmentResult.objects.filter(
            user=self.request.user
        )