from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank= True, null=True)
    is_done = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Tambahkan Kelas
    class Meta:
        # Urutkan secara descending
        ordering = ['-created_at']

    def __str__(self):
        return self.title

# Create your models here.
