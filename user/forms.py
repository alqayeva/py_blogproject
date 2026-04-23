from django import forms
from django.contrib.auth.models import User
import re

username_compiler = re.compile(r'^[a-zA-Z0-9_]+$')

class RegisterForm(forms.Form):
    firstname = forms.CharField(max_length=50)
    lastname = forms.CharField(max_length=50)
    email = forms.EmailField()
    username = forms.CharField(max_length=50)
    password = forms.CharField(widget=forms.PasswordInput)
    password_again = forms.CharField(widget=forms.PasswordInput)

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if not username_compiler.match(username):
            raise forms.ValidationError('Username-niz duzgun daxil edilmeyib')
        elif User.objects.filter(username=username).exists():
            raise forms.ValidationError('Bu sistemde bele username movcuddur')
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email')
        return email

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password_again = cleaned_data.get('password_again')
        if password and password_again and password != password_again:
            raise forms.ValidationError('Sifrenizi tekrar yoxlayin')

    def save(self):
        username = self.cleaned_data.get('username')
        firstname = self.cleaned_data.get('firstname')
        lastname = self.cleaned_data.get('lastname')
        email = self.cleaned_data.get('email')
        password = self.cleaned_data.get('password')
        user = User.objects.create_user(
            username=username,
            first_name=firstname,
            last_name=lastname,
            email=email,
            password=password
        )
        return user


class LoginForm(forms.Form):
    username=forms.CharField()
    password=forms.CharField(widget=forms.PasswordInput)
    
    def clean(self):
        super().clean()