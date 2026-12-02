import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.exceptions import ValidationError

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


@csrf_exempt
def componentes(request):
    if request.method == "GET":
        lista = []

        for componente in Componente.objects.all().order_by("nome"):
            lista.append(componente_para_dict(componente))

        return JsonResponse({"componentes": lista})

    if request.method == "POST":
        try:
            dados = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse(
                {"erro": "JSON inválido."}, status=400
            )

        if not isinstance(dados, dict):
            return JsonResponse(
                {"erro": "Dados inválidos."}, status=400
            )

        for campo in ["nome", "fabricante", "categoria", "preco"]:
            if dados.get(campo) in (None, ""):
                return JsonResponse(
                    {"erro": f"O campo {campo} é obrigatório."},
                    status=400
                )

        componente = Componente(
            nome=dados["nome"],
            fabricante=dados["fabricante"],
            categoria=dados["categoria"],
            preco=dados["preco"],
            disponivel=dados.get("disponivel", True),
        )

        try:
            componente.full_clean()
        except ValidationError:
            return JsonResponse(
                {"erro": "Dados inválidos."}, status=400
            )

        componente.save()

        return JsonResponse(
            componente_para_dict(componente), status=201
        )

    return JsonResponse(
        {"erro": "Método não permitido."}, status=405
    )


def componente_detalhe(request, id):
    try:
        componente = Componente.objects.get(id=id)
    except Componente.DoesNotExist:
        return JsonResponse(
            {"erro": "Componente não encontrado."}, status=404
        )

    return JsonResponse(componente_para_dict(componente))