from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class UMKMProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='umkm_profile'
    )
    nama_usaha = models.CharField(max_length=100)
    kategori_usaha = models.CharField(max_length=100)
    nomor_wa = models.CharField(max_length=20)
    alamat_usaha = models.TextField()
    deskripsi_singkat = models.TextField(blank=True)
    logo_usaha = models.ImageField(
        upload_to='logo_umkm/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.nama_usaha or self.user.username


@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    if created:
        UMKMProfile.objects.get_or_create(user=instance)
    else:
        UMKMProfile.objects.get_or_create(user=instance)
