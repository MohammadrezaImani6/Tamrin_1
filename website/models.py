from django.db import models


class Contact(models.Model):
    full_name = models.CharField(max_length=300)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    message = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created_date",)

    def __str__(self):
        return self.full_name
