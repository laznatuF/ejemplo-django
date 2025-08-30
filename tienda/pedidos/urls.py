from django.urls import path
from .views import detalle_pedido, portada_pedidos

urlpatterns = [
    path('detalle/',detalle_pedido,name='detalle'),
    path('portada/',portada_pedidos, name='portada' )
]