from django.contrib import admin
from .models import Cuenta, Movimiento


@admin.register(Cuenta)
class CuentaAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'saldo', 'user')
    search_fields = ('usuario', 'user__username')


@admin.register(Movimiento)
class MovimientoAdmin(admin.ModelAdmin):
    list_display = ('cuenta', 'tipo', 'monto', 'fecha')
    list_filter = ('tipo', 'fecha')
    search_fields = ('cuenta__usuario',)
