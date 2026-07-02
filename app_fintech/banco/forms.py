import re

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

USERNAME_RE = re.compile(r'^[A-Za-z0-9_]+$') #El documento de requerimientos pide que el usuario tenga solamente letras, números y guiones bajos.


class BancoUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, label='Correo electrónico')

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def clean_username(self):
        username = self.cleaned_data['username']
        if len(username) < 4 or len(username) > 12 or not USERNAME_RE.match(username):
            raise forms.ValidationError('El username no cumple con los requerimientos esperados.')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('El username ya está en uso.')
        return username

    def clean_password1(self):
        password = self.cleaned_data.get('password1', '').strip()
        has_upper = re.search(r'[A-Z]', password)
        has_lower = re.search(r'[a-z]', password)
        has_digit = re.search(r'\d', password)
        if len(password) < 8 or ' ' in password or not (has_upper and has_lower and has_digit):
            raise forms.ValidationError('El password no cumple con los requerimientos.')
        return password

    def clean_password2(self):
        password1 = self.cleaned_data.get('password1')
        password2 = (self.cleaned_data.get('password2') or '').strip()
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError(
                self.error_messages['password_mismatch'],
                code='password_mismatch',
            )
        return password2
