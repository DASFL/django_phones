from django.urls import path
from .views import show_catalog, show_product

urlpatterns = [
    path('catalog/', show_catalog, name='catalog'),
    path('catalog/<slug:slug>/', show_product, name='phone'),
]