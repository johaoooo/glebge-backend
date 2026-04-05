from django.urls import path
from produits import views

urlpatterns = [
    path('', views.produit_list, name='produit-list'),
]
