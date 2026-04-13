from django.shortcuts import render
from django.http import Http404


cars = [
    {"id": 1, "name": "Gentra", "color": "Qora", "price": "13,000$"},
    {"id": 2, "name": "Cobalt", "color": "Oq", "price": "11,000$"},
    {"id": 3, "name": "Malibu", "color": "Jigarrang", "price": "30,000$"},
    {"id": 4, "name": "Tracker", "color": "Qizil", "price": "22,000$"},
]


def all_cars(request):

    return render(request, 'all_cars.html', {'cars': cars})


def car_detail(request, car_id):
    topilgan_mashina = None
    for m in cars:
        if m["id"] == car_id:
            topilgan_mashina = m
            break

    if topilgan_mashina:
        return render(request, 'car_detail.html', {'car': topilgan_mashina})
    else:
        raise Http404("Topilmadi")


def about_us(request):
    info = {
        "nomi": "Auto Center",
        "manzil": "Farg'ona",
        "tel": "998901234567",
        "email": "auto@test.uz"
    }
    return render(request, 'about.html', {'info': info})