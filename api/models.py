from django.db import models

# Create your models here.


class ShortURL(models.Model):
    original = models.URLField(max_length=2048)
    code = models.CharField(max_length=16, unique=True, db_index=True)
    clicks = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def short_link(self, request):
        return request.build_absolute_uri(f'/{self.code}')