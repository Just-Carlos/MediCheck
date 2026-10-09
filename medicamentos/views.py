
from django.shortcuts import render
from .models import Identificador


def consultar(request):
    codigo = ""
    identificador = None
    mensagem = None
    resultado = None

    if request.method == "POST":
        codigo = request.POST.get("codigo", "").strip()

        if not codigo:
            mensagem = "Introduz um identificador para continuar."
            resultado = "vazio"
        else:
            identificador = (
                Identificador.objects
                .select_related("lote", "lote__medicamento")
                .filter(codigo__iexact=codigo)
                .first()
            )

            if identificador is None:
                mensagem = (
                    "Este identificador não foi encontrado "
                    "na base de dados do MediCheck."
                )
                resultado = "nao_encontrado"

            elif identificador.estado == "SUSPENSO":
                mensagem = (
                    "Este identificador está suspenso. "
                    "Procura confirmação junto de um farmacêutico "
                    "ou de uma entidade competente."
                )
                resultado = "suspenso"

            elif identificador.estado == "SINALIZADO":
                mensagem = (
                    "Este identificador está sinalizado e "
                    "necessita de verificação adicional."
                )
                resultado = "sinalizado"

            else:
                mensagem = (
                    "O identificador foi encontrado e está "
                    "marcado como ativo na base de dados."
                )
                resultado = "reconhecido"

    return render(
        request,
        "medicamentos/consulta.html",
        {
            "codigo": codigo,
            "identificador": identificador,
            "mensagem": mensagem,
            "resultado": resultado,
        },
    )

def abertura(request):
    return render(request, "medicamentos/abertura.html")


def introducao(request):
    return render(request, "medicamentos/introducao.html")


def inicio(request):
    return render(request, "medicamentos/inicio.html")


def escanear(request):
    return render(request, "medicamentos/escanear.html")

