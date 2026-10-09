
from django.db import models


class Medicamento(models.Model):
    nome = models.CharField(max_length=200)
    principio_ativo = models.CharField(max_length=200)
    fabricante = models.CharField(max_length=200)
    numero_registo = models.CharField(
        max_length=100,
        blank=True
    )
    origem = models.CharField(max_length=100)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome


class Lote(models.Model):
    medicamento = models.ForeignKey(
        Medicamento,
        on_delete=models.CASCADE,
        related_name="lotes"
    )
    codigo_lote = models.CharField(max_length=100)
    data_fabrico = models.DateField(null=True, blank=True)
    data_validade = models.DateField()
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["medicamento", "codigo_lote"],
                name="lote_unico_por_medicamento"
            )
        ]

    def __str__(self):
        return f"{self.medicamento.nome} - Lote {self.codigo_lote}"


class Identificador(models.Model):
    class Estado(models.TextChoices):
        ATIVO = "ATIVO", "Ativo"
        SUSPENSO = "SUSPENSO", "Suspenso"
        SINALIZADO = "SINALIZADO", "Sinalizado"

    lote = models.ForeignKey(
        Lote,
        on_delete=models.PROTECT,
        related_name="identificadores"
    )
    codigo = models.CharField(max_length=150, unique=True)
    estado = models.CharField(
        max_length=20,
        choices=Estado.choices,
        default=Estado.ATIVO
    )
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.codigo
