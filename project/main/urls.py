from django.urls import path
from .views import all_cars, car_detail, about_us

urlpatterns = [
    path('', all_cars, name='all_cars'),
    path('car/<int:car_id>/', car_detail, name='car_detail'),
    path('about/', about_us, name='about'),
]