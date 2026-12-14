from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UMKMProfile


class UMKMRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    nama_usaha = forms.CharField(max_length=100)
    kategori_usaha = forms.CharField(max_length=100)
    nomor_wa = forms.CharField(max_length=20)
    alamat_usaha = forms.CharField(widget=forms.Textarea)
    deskripsi_singkat = forms.CharField(
        widget=forms.Textarea,
        required=False
    )
    logo_usaha = forms.ImageField(required=False)

    class Meta:
        model = User
        fields = [
            'username', 'email', 'password1', 'password2',
            'nama_usaha', 'kategori_usaha', 'nomor_wa',
            'alamat_usaha', 'deskripsi_singkat', 'logo_usaha'
        ]

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']

        if commit:
            user.save()
            profile, created = UMKMProfile.objects.get_or_create(
                user=user
            )
            profile.nama_usaha = self.cleaned_data['nama_usaha']
            profile.kategori_usaha = self.cleaned_data['kategori_usaha']
            profile.nomor_wa = self.cleaned_data['nomor_wa']
            profile.alamat_usaha = self.cleaned_data['alamat_usaha']
            profile.deskripsi_singkat = self.cleaned_data[
                'deskripsi_singkat'
            ]
            profile.logo_usaha = self.cleaned_data.get('logo_usaha')
            profile.save()

        return user


class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']


class UMKMProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = UMKMProfile
        fields = [
            'nama_usaha',
            'kategori_usaha',
            'nomor_wa',
            'alamat_usaha',
            'deskripsi_singkat',
            'logo_usaha'
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
