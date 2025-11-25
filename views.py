from django.shortcuts import redirect

# Delegate to the orders app views to keep templates and logic consistent
from orders import views as orders_views


def home(request):
    return orders_views.home(request)


def register_view(request):
    return orders_views.register(request)


def login_view(request):
    return orders_views.login_view(request)


def logout_view(request):
    return orders_views.logout_view(request)


def cart_update(request):
    return orders_views.cart_update(request)


def cart(request):
    return orders_views.cart_view(request)


def checkout(request):
    return orders_views.checkout(request)


def get_coffee_price(request):
    return orders_views.get_coffee_price(request)


def menu_view(request):
    # reuse orders.home as the menu for now
    return orders_views.home(request)


# Create your views here.
