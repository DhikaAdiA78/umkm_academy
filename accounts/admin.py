from django.contrib import admin
from .models import UMKMProfile


@admin.register(UMKMProfile)
class UMKMProfileAdmin(admin.ModelAdmin):
    list_display = ('nama_usaha', 'user', 'kategori_usaha', 'nomor_wa')
    list_filter = ('kategori_usaha',)
    search_fields = ('nama_usaha', 'user__username', 'nomor_wa')