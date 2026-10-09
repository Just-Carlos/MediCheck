from django.urls import path
from . import views

urlpatterns = [
    path("", views.abertura, name="abertura"),
    path("introducao/", views.introducao, name="introducao"),
    path("inicio/", views.inicio, name="inicio"),
    path("escanear/", views.escanear, name="escanear"),
    path("consultar/", views.consultar, name="consultar"),
]
