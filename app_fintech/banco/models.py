from django.contrib.auth.models import User
from django.db import models


class Cuenta(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='cuenta',
        null=True,
        blank=True,
    )
    usuario = models.CharField(max_length=12, unique=True)
    saldo = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return self.usuario


class Movimiento(models.Model):
    cuenta = models.ForeignKey(
        Cuenta,
        on_delete=models.CASCADE,
        related_name='movimientos'
    )
    tipo = models.CharField(max_length=30)
    monto = models.DecimalField(max_digits=12, decimal_places=2)
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.tipo} - {self.monto}"
