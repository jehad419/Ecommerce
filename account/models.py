from django.db import models
from django.contrib.auth.models import User
from shared.models import TimeStampMixin

class Customer(TimeStampMixin):
    user = models.OneToOneField(
        to=User, 
        on_delete=models.CASCADE,
        related_name='customer'
    )
    phone = models.CharField(
        max_length=14,
        null=True,
        blank=True
    )
    profile_img = models.ImageField(
        upload_to='profile_pic/',
        null=True,
        blank=True

    )

    def __str__(self):
        return self.user.username

class CustomerAddress(TimeStampMixin):
    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='addresses'
    )
    address = models.TextField()

    def __str__(self):
        return self.address 