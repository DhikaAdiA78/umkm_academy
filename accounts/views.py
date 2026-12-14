from django import forms
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm

from .forms import (
    UMKMRegisterForm,
    UserUpdateForm,
    UMKMProfileUpdateForm
)
from .models import UMKMProfile
from gallery.models import Product


class DashboardProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'category', 'price', 'description', 'image']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Contoh: Es Teh Kampul Segar'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Contoh: 5000'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Deskripsi singkat keunggulan produk...'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }


def register_view(request):
    if request.method == 'POST':
        form = UMKMRegisterForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            # Pastikan logo_usaha ikut tersimpan jika ada di form registrasi
            if 'logo_usaha' in request.FILES:
                profile, _ = UMKMProfile.objects.get_or_create(user=user)
                profile.logo_usaha = request.FILES['logo_usaha']
                profile.save()
            login(request, user)
            messages.success(request, 'Registrasi berhasil!')
            return redirect('dashboard')
    else:
        form = UMKMRegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard_view(request):
    profile, created = UMKMProfile.objects.get_or_create(user=request.user)
    user_form = UserUpdateForm(instance=request.user)
    profile_form = UMKMProfileUpdateForm(instance=profile)
    product_form = DashboardProductForm()

    if request.method == 'POST':
        # 1. Jika user menekan tombol Simpan Perubahan Profil
        if 'update_profile' in request.POST:
            user_form = UserUpdateForm(request.POST, instance=request.user)
            profile_form = UMKMProfileUpdateForm(request.POST, request.FILES, instance=profile)
            if user_form.is_valid() and profile_form.is_valid():
                user_form.save()
                profile_form.save()
                messages.success(request, 'Profil usaha & logo berhasil diperbarui!')
                return redirect('dashboard')

        # 2. Jika user menekan tombol Upload Produk ke Etalase
        elif 'add_product' in request.POST:
            product_form = DashboardProductForm(request.POST, request.FILES)
            if product_form.is_valid():
                product = product_form.save(commit=False)
                product.umkm_name = profile.nama_usaha or request.user.username
                product.whatsapp = profile.nomor_wa or '628000000000'
                product.save()
                messages.success(request, f'Produk "{product.name}" berhasil ditambahkan ke Etalase Galeri!')
                return redirect('dashboard')

    my_products = Product.objects.filter(umkm_name=profile.nama_usaha) if profile.nama_usaha else Product.objects.none()

    context = {
        'user_form': user_form,
        'profile_form': profile_form,
        'product_form': product_form,
        'profile': profile,
        'my_products': my_products,
    }
    return render(request, 'accounts/dashboard.html', context)