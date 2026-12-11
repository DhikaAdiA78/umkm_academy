from django.db import models
from django.utils import timezone

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('kuliner', 'Kuliner & Minuman'),
        ('fashion', 'Fashion & Batik'),
        ('kerajinan', 'Kerajinan Tangan'),
        ('jasa', 'Jasa & Kreatif'),
    ]

    name = models.CharField(max_length=150, verbose_name="Nama Produk")
    umkm_name = models.CharField(max_length=150, verbose_name="Nama Usaha UMKM")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='kuliner', verbose_name="Kategori")
    price = models.PositiveIntegerField(verbose_name="Harga (Rp)")
    description = models.TextField(verbose_name="Deskripsi Produk")
    image = models.ImageField(upload_to='gallery/', verbose_name="Foto Produk")
    whatsapp = models.CharField(max_length=20, help_text="Contoh: 6281234567890", verbose_name="Nomor WhatsApp")
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.umkm_name}"