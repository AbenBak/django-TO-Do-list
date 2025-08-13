from dataclasses import field
from pyexpat import model
from django import forms
from .models import *
class To_do_form(forms.ModelForm):
    class Meta:
        model=To_do
        fields=['title', 'descript', 'date', 'important','until']
class RegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    password_confirm = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']
        help_texts = {
            'username': None,  
            'email': None,
            'password': None,
        }
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password_confirm = cleaned_data.get("password_confirm")

        if password!= password_confirm:
            raise forms.ValidationError("Пароли не совпадают.")
class Login_Form(forms.Form):
    username = forms.CharField(max_length=150, required=True, widget=forms.TextInput(
        attrs={'placeholder': 'Введите логин'}
    ))
    password = forms.CharField(widget=forms.PasswordInput(
        attrs={'placeholder': 'Введите пароль'}
    ))
class search(forms.Form):
    search_query =forms.CharField(max_length=100,required=False, label="Search")