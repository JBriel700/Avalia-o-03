from django.urls import path
from . import views

urlpatterns = [
    path("", views.pagina),
    path("api/componentes/", views.componentes),
    path("api/componentes/<int:id>/", views.componente_detalhe),
]