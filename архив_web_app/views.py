from django.shortcuts import render
from .models import Web_app
from django.db.models import Avg, DecimalField
from django.db.models.functions import Cast


def index(request):
    # Получаем значение фильтра из GET‑параметра
    ticker_filter = request.GET.get('ticker', '').strip()

    if ticker_filter:
        # Фильтруем записи по тикеру (без учёта регистра)
        table = Web_app.objects.filter(
            coin_ticker__icontains=ticker_filter
        )
    else:
        # Если фильтр не задан, показываем все записи
        table = Web_app.objects.all()

    return render(request, 'архив_web_app/index.html', {
        'table': table,
        'ticker_filter': ticker_filter
    })

def index_1(request):

    """Отображаем средние цены и находимтоп-4 для подсветки"""
    # 1. Получаем список средних цен
    # Группируем по названию валюты и считаем среднюю цену
    avg_prices_query = Web_app.objects.annotate(
        price_decimal=Cast('price', DecimalField(max_digits=25, decimal_places=5))
    ).values('coin_name', 'coin_ticker').annotate(
        avg_price=Avg('price_decimal')
    ).order_by('-avg_price')  # Сортируем от большего к меньшему для  поиска ТОПа

    # Превращаем QuerySet в список
    avg_prices_list = list(avg_prices_query)

    # 2. Находим порог цены для ТОП-4
    # Если монет больше 4, берем цену 4-й монеты. Если меньше — берем последнюю.
    top_threshold = 0
    if avg_prices_list:
        index_limit = min(len(avg_prices_list), 4) - 1
        top_threshold = avg_prices_list[index_limit]['avg_price']
        print(avg_prices_list)
        print(avg_prices_list[index_limit])
        print(top_threshold)

    return render(request, 'архив_web_app/index_1.html', {
        'avg_prices': avg_prices_list,
        'top_threshold': top_threshold  # Передаем порог в шаблон
    })