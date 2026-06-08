"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", views.index, name="indexPage"),
    path("formfilm/",views.formFilm, name="formFilm"),
    path("film/",views.postFilm, name="postFilm"),
    path("film/<uuid:id>/", views.getFilm, name="getFilm"),
    path("film/update/", views.updateFilm, name="updateFilm"),
    path('update-film-form/<uuid:id>/', views.updateFilmForm, name="updateFilmForm"),
    path("film/delete/",views.deleteFilm,name="deleteFilm"),
    path("review/delete/", views.deletedReview, name='deletedReview'),
    path('review/create/',views.createReview, name='createReview'),
    path('ganres/', views.getGenres, name='genresPage'),
    path('genres/create/', views.createGenre, name='createGenre'),
    path('genres/delete/', views.deletedGenre, name='deletedGenre'),
]
