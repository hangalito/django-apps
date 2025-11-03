from django.conf import settings
from django.db import models
from django.urls import reverse


class Contact(models.Model):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name='contacts',
        on_delete=models.CASCADE,
    )
    name = models.CharField(max_length=45)
    surname = models.CharField(max_length=45)
    tel = models.CharField(max_length=15)
    email = models.CharField(max_length=200, blank=True, null=True)
    birthdate = models.DateField(blank=True, null=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    notes = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ['name', 'surname', '-created']
        indexes = [
            models.Index(fields=['tel', 'email']),
        ]

    def __str__(self):
        return f'{self.name} {self.surname}'

    def get_absolute_url(self):
        return reverse(
            'contacts:details',
            args=[
                self.id
            ]
        )
