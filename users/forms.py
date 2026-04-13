from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm



class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label='Логин',
        widget=forms.TextInput(attrs={'class': 'form-input'})
    )
    password = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput(attrs={'class': 'form-input'})
    )

    class Meta:
        model = get_user_model()
        fields = ['username', 'password']


class RegistrationForm(forms.ModelForm):
    username = forms.CharField(label='Логин')
    first_name =forms.CharField(label='Имя')
    last_name=forms.CharField(label='Фамилия')
    password = forms.CharField(label='Пароль',widget=forms.PasswordInput())
    password2 = forms.CharField(label='Повтор пароля',widget=forms.PasswordInput())

    class Meta:
        model=get_user_model()
        fields=('username','first_name','last_name','password','password2')
        labels={
            'username':"Логин",
            'first_name': "Имя",
            'last_name': "Фамилия",
        }
    def clean_password2(self):
        cd=self.cleaned_data
        if cd['password']!=cd['password2']:
            raise forms.ValidationError("Пароли не совпадают!")
        return cd['password2']