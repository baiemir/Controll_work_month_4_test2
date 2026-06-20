from django import forms
from django.contrib.auth.models import User

class UseForm(forms.ModelForm):
    email = forms.CharField(label="E-mail")
    password = forms.CharField(widget=forms.PasswordInput(), label="Пароль")
    second_password = forms.CharField(widget=forms.PasswordInput(), label="Повторить")

    class Meta:
        model = User
        fields = ["email", "password", "second_password"]

    def clean(self) -> dict[str, any]:
        cleaned_data = super().clean()
    
        password = cleaned_data.get("password")
        second_password = cleaned_data.get('second_passwod')

        if password and second_password:
            if password != second_password:
                raise forms.ValidationError("Пароли должны совпадать")
    
        return cleaned_data
    
class LoginUserForm(forms.Form):
    email = forms.CharField()
    password = forms.CharField()
    