
from django.contrib import admin
from .models import Medicamento, Lote, Identificador


@admin.register(Medicamento)
class MedicamentoAdmin(admin.ModelAdmin):
    list_display = (
        "nome",
        "principio_ativo",
        "fabricante",
        "origem",
    )
    search_fields = (
        "nome",
        "principio_ativo",
        "fabricante",
        "numero_registo",
    )


@admin.register(Lote)
class LoteAdmin(admin.ModelAdmin):
    list_display = (
        "codigo_lote",
        "medicamento",
        "data_fabrico",
        "data_validade",
    )
    search_fields = (
        "codigo_lote",
        "medicamento__nome",
    )
    list_filter = ("data_validade",)


@admin.register(Identificador)
class IdentificadorAdmin(admin.ModelAdmin):
    list_display = (
        "codigo",
        "lote",
        "estado",
        "criado_em",
    )
    search_fields = (
        "codigo",
        "lote__codigo_lote",
        "lote__medicamento__nome",
    )
    list_filter = ("estado",)
