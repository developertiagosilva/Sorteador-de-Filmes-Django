from django.urls import path
from . import views

urlpatterns = [
    path("", views.sorteio, name="sorteio"),
    path("historico/", views.historico, name="historico"),
]