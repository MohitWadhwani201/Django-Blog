# from django import forms

# class blogform(forms.Form):
#     username=forms.CharField()
#     blog_title=forms.CharField()
#     blog_description=forms.CharField()
#     blog_video = forms.FileField()

# class login(forms.Form):
#     username=forms.CharField()
#     password=forms.CharField(widget=forms.PasswordInput)

from django import forms
from .models import User


# 🔹 Registration Form (ModelForm)
class RegistrationForm(forms.ModelForm):
    class Meta:
        model = User
        fields = [
            'firstname',
            'lastname',
            'contactdetail',
            'email',
            'username',
            'password',
            'city',
            'state',
            'roll'
        ]
        widgets = {
            'password': forms.PasswordInput()
        }


# 🔹 Blog Form
class BlogForm(forms.Form):
    blog_title = forms.CharField(max_length=200)
    blog_description = forms.CharField(widget=forms.Textarea)
    blog_video = forms.FileField(required=False)


# 🔹 Login Form
class LoginForm(forms.Form):
    username = forms.CharField(max_length=100)
    password = forms.CharField(widget=forms.PasswordInput())