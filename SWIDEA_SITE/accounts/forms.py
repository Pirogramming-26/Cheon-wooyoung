from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class SignupForm(UserCreationForm):
    nickname = forms.CharField(
        max_length=20,
        required=True,
        label='닉네임'
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ['username', 'nickname']