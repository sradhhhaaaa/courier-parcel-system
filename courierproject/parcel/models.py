from django.db import models

class Parcel(models.Model):
    sender_name = models.CharField(max_length=100)
    receiver_name = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.sender_name
