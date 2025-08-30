from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def detalle_pedido(request):
    return HttpResponse("Pedido #1500 - Fecha: 14/08/2025 - Estado: En proceso")


context = {"nombre":"Juan", "edad":30, "empleado": True,
            "mascotas":["Manchas","Boby","Firulais"],
            "familia":{"Madre":"Carla", "Padre":"Roberto","Hermano":"Lucas"}
            }

def portada_pedidos(request):
    return render(request,'pedidos/index.html',context)