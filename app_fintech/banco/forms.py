from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class BancoUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, label='Correo electrónico')

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def clean_username(self):
        username = self.cleaned_data['username']
        if len(username) < 4 or len(username) > 12:
            raise forms.ValidationError('El nombre de usuario debe tener entre 4 y 12 caracteres.')
        return username
