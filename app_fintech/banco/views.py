from decimal import Decimal, InvalidOperation

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import redirect, render

from .forms import BancoUserCreationForm
from .models import Cuenta, Movimiento


def index(request):
    return render(request, 'index.html')


def register(request):
    if request.method == 'POST':
        form = BancoUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            cuenta = Cuenta.objects.create(user=user, usuario=user.username, saldo=0)
            login(request, user)
            messages.success(request, 'Registro exitoso. Bienvenido!')
            return redirect('account')
    else:
        form = BancoUserCreationForm()
    return render(request, 'registro.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, 'Has iniciado sesión correctamente.')
            return redirect('account')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'Has cerrado sesión.')
    return redirect('index')


def banco_info(request):
    return render(request, 'banco.html')


@login_required(login_url='login')
def account(request):
    cuenta, _ = Cuenta.objects.get_or_create(user=request.user, defaults={
        'usuario': request.user.username,
        'saldo': 0,
    })

    if request.method == 'POST':
        action = request.POST.get('action')
        try:
            monto = Decimal(request.POST.get('monto', '0'))
        except InvalidOperation:
            messages.error(request, 'Ingrese un monto válido.')
            return redirect('account')

        if monto <= 0:
            messages.error(request, 'El monto debe ser mayor que cero.')
            return redirect('account')

        if action == 'deposit':
            cuenta.saldo += monto
            cuenta.save()
            Movimiento.objects.create(cuenta=cuenta, tipo='Depósito', monto=monto)
            messages.success(request, f'Depósito de ${monto:.2f} realizado con éxito.')
        elif action == 'withdraw':
            if cuenta.saldo >= monto:
                cuenta.saldo -= monto
                cuenta.save()
                Movimiento.objects.create(cuenta=cuenta, tipo='Retiro', monto=monto)
                messages.success(request, f'Retiro de ${monto:.2f} realizado con éxito.')
            else:
                messages.error(request, 'Saldo insuficiente para ese retiro.')
        return redirect('account')

    movimientos = cuenta.movimientos.order_by('-fecha')[:8]
    return render(request, 'cuenta.html', {
        'cuenta': cuenta,
        'movimientos': movimientos,
    })
