from django.urls import path
from .views import catalog, orders, order_create

urlpatterns = [
    path('', catalog),
    path('orders/', orders),
    path('order_create/', order_create)
]