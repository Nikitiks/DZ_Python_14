from django.db import models
import uuid
import datetime
# Create your models here.

class Genre(models.Model):
    id = models.UUIDField(
        primary_key= True,
        default=uuid.uuid4,
        editable=False
    )
    name = models.CharField(null=False,max_length=200, unique=True)

    def __str__(self):
        return f"{self.name}"

    class Meta:
        db_table='dj_genres'

class Film(models.Model):
    id = models.UUIDField(
        primary_key= True,
        default=uuid.uuid4,
        editable=False
    )

    title = models.CharField(null=False, max_length=300)

    description = models.CharField(null=False, max_length=1200)

    dateCreation =models.DateField(null=False)

    country = models.CharField(null=False, max_length=200)

    imageUrl = models.URLField(null=True, blank=True, max_length=255)

    rating = models.IntegerField(null=False)

    genre = models.ManyToManyField(
        Genre,
        related_name='films'
    )

    @property
    def empty_stars(self):
        return range(5 - self.rating) 

    @property
    def full_stars(self):
        return range(self.rating)
    
    def next_username(self):
        count = self.reviews.count()
        return f"testUser{count}"
    
    def __str__(self):
        return f"""
FilmId: {self.id}
Title: {self.title}
Date creation: {self.dateCreation}
Country: {self.country}
Rating: {self.rating}
ImageURL: {self.imageUrl}
Description: {self.description}
"""

    class Meta:
        db_table = "dj_films"
    

class Review(models.Model):
    id = models.UUIDField(
        primary_key= True,
        default=uuid.uuid4,
        editable=False
    )
    username = models.CharField(null=False, max_length=300)
    text = models.TextField(null=False,max_length=3000)
    create_at = models.DateTimeField(auto_now_add=True)
    is_deleted = models.BooleanField(null=False,default=False)
    film = models.ForeignKey(
        Film,
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    def __str__(self):
        return f"""
Id: {self.id}
User name: {self.username}
Text: {self.text}
"""

    class Meta:
        db_table="dj_reviews"
        permissions = [
            ('can_moderate_reviews', 'Может модерировать отзывы')
        ]

