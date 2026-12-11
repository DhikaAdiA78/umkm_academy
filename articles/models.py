from django.db import models
from django.utils import timezone

class Article(models.Model):
    CATEGORY_CHOICES = [
        ('pemasaran', 'Pemasaran Digital'),
        ('keuangan', 'Keuangan & Pembukuan'),
        ('branding', 'Branding & Kemasan'),
        ('operasional', 'Manajemen Usaha'),
    ]

    title = models.CharField(max_length=200, verbose_name="Judul Materi")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='pemasaran', verbose_name="Kategori")
    summary = models.TextField(max_length=300, verbose_name="Ringkasan Singkat")
    content = models.TextField(verbose_name="Isi Lengkap Materi")
    thumbnail = models.ImageField(upload_to='articles/', blank=True, null=True, verbose_name="Gambar Thumbnail")
    author = models.CharField(max_length=100, default="Tim UMKM Academy", verbose_name="Penulis")
    created_at = models.DateTimeField(default=timezone.now, verbose_name="Tanggal Publikasi")

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.titles