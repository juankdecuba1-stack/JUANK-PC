from django.urls import path
from . import views

app_name = "catalogo"

urlpatterns = [
    path("", views.lista_audiovisuales, name="lista_audiovisuales"),
    path("buscar/", views.buscar, name="buscar"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("chat/", views.chat_view, name="chat"),
    path("<int:pk>/", views.detalle_audiovisual, name="detalle_audiovisual"),
]
