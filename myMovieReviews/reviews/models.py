from django.db import models

class Director(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Review(models.Model):
    GENRE_CHOICES = [
        ('action', 'Action'),
        ('comedy', 'Comedy'),
        ('drama', 'Drama'),
        ('romance', 'Romance'),
        ('horror', 'Horror'),
        ('thriller', 'Thriller'),
        ('sf', 'SF'),
        ('fantasy', 'Fantasy'),
        ('animation', 'Animation'),
    ]

    title = models.CharField(max_length=50)
    release_year = models.PositiveIntegerField()
    director = models.ForeignKey(
        Director,
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    actor = models.CharField(max_length=50)
    genre = models.CharField(max_length=20, choices=GENRE_CHOICES)
    rating = models.DecimalField(max_digits=2, decimal_places=1)
    runtime = models.PositiveIntegerField()
    content = models.TextField()

    def __str__(self):
        return self.title