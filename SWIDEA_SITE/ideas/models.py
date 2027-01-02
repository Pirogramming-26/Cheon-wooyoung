from django.db import models
from django.conf import settings
from devtools.models import DevTool


class Idea(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='ideas/')
    content = models.TextField()
    interest = models.PositiveIntegerField(default=0)

    devtool = models.ForeignKey(
        DevTool,
        on_delete=models.SET_NULL,
        null=True,
        related_name='ideas'
    )

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='ideas'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class IdeaStar(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='stars'
    )

    idea = models.ForeignKey(
        Idea,
        on_delete=models.CASCADE,
        related_name='stars'
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'idea'],
                name='unique_idea_star'
            )
        ]