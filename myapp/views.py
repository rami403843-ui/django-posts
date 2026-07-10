import datetime
import random
from django.http import HttpResponse


def home(request):
    return HttpResponse("Меня зовут Эльдар! Я учусь программировать на Python.")


def about(request):
    return HttpResponse("Я студент, изучаю Django. Это моя первая практика с веб-фреймворком.")


def now(request):
    return HttpResponse(f"Сейчас {datetime.datetime.now().strftime('%H:%M:%S')}")


def hello(request):
    name = request.GET.get('name', 'Гость')
    return HttpResponse(f"Привет, {name}!")


def add(request):
    a = int(request.GET.get('a', 0))
    b = int(request.GET.get('b', 0))
    return HttpResponse(f"Сумма: {a + b}")


def joke(request):
    jokes = ["Байт — это укус программиста.", "Python — не только змея!", "Тостер — хлебный сервер."]
    return HttpResponse(random.choice(jokes))
