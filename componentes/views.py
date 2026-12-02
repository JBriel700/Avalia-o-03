from django.http import JsonResponse
from .models import Componente


def componente_para_dict(componente):
    return {
        "id": componente.id,
        "nome": componente.nome,
        "fabricante": componente.fabricante,
        "categoria": componente.categoria,
        "preco": componente.preco,
        "disponivel": componente.disponivel,
    }


def componentes(request):
    lista = []

    for componente in Componente.objects.all().order_by("nome"):
        lista.append(componente_para_dict(componente))

    return JsonResponse({"componentes": lista})


def componente_detalhe(request, id):
    try:
        componente = Componente.objects.get(id=id)
    except Componente.DoesNotExist:
        return JsonResponse(
            {"erro": "Componente não encontrado."}, status=404
        )

    return JsonResponse(componente_para_dict(componente))