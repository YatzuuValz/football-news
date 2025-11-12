from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    # Relasi one-to-one dengan model User bawaan Django
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')

    # Tambahan data profil (opsional, bisa disesuaikan kebutuhan proyekmu)
    full_name = models.CharField(max_length=100, blank=True, null=True)

    def _str_(self):
        return self.user.username