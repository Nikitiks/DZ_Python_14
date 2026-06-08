from django.shortcuts import render, redirect
from .models import Film, Review, Genre
from .forms import FilmForm, ReviewForm, GenreForm
from django.conf import settings
from django.core.files.storage import FileSystemStorage
from datetime import datetime
from django.http import HttpResponseNotAllowed, HttpResponseNotFound
# Create your views here.


def index(request):    
    films = Film.objects.all()
    sort_list = []

    if request.GET.get("sortByTitle"):
        sort_list.append("title")
    if request.GET.get("sortByRating"):
        sort_list.append("-rating")
    if request.GET.get("sortByDate"):
        sort_list.append("dateCreation")

    if sort_list:
        films = films.order_by(*sort_list)

    return render(request,"filmsPage.html",{"films": films})

def formFilm(request):
    return render(request,"form-film.html",{"form":FilmForm()})

def postFilm(request):
    if request.method == "POST":
        filmForm = FilmForm(request.POST,request.FILES)
        if filmForm.is_valid():
            title = filmForm.cleaned_data['title_field']
            description = filmForm.cleaned_data['description_field']
            dateCreation = filmForm.cleaned_data['dateCreation_field']
            country = filmForm.cleaned_data['country_field']
            rating = filmForm.clean_rating()

            image = filmForm.cleaned_data['image_field']

            image_url = None
            if image:
                fs = FileSystemStorage(location=str(settings.BASE_DIR / "project/static/images"))
                file_type = image.name.split(".")[-1]
                file_name = fs.save(f"{datetime.timestamp(datetime.now())}.{file_type}", image)
                image_url = f"/static/images/{file_name}"

            genres = filmForm.cleaned_data['genre_field']

            film = Film.objects.create(title = title,
                                description=description,
                                dateCreation=dateCreation,
                                country=country,
                                imageUrl=image_url,
                                rating=rating)
            
            film.genre.set(genres)

            return redirect("indexPage")
        else:
            return render(request, "form-film.html", {"form": filmForm})
    print("Error")
    return HttpResponseNotAllowed(["POST",])

def getFilm(request,id):

    try:

        film = Film.objects.get(id=id)
        reviews = film.reviews.filter(is_deleted=False)
        reviewForm = ReviewForm(initial={'filmId':film.id})
        return render(request,"filmDetail.html",{"film": film,'reviews':reviews,"reviewForm":reviewForm})
    except Exception as err:
        print(err)
        return HttpResponseNotFound("Film not found")
    
def updateFilmForm(request,id):
    film = Film.objects.get(id=id)
    form = FilmForm(initial={
        "id": film.id,
        "title_field": film.title,
        "description_field": film.description,
        "dateCreation_field": film.dateCreation,
        "country_field": film.country,
        "rating_field": film.rating,
        "genre_field": film.genre.all()
    })
    return render(request,"filmUpdate.html",{"form":form})
    
def updateFilm(request):
    
    if request.method =="POST":
        
        filmForm = FilmForm(request.POST,request.FILES)
        print("IS VALID:", filmForm.is_valid())
        print("ERRORS:", filmForm.errors)
        if filmForm.is_valid():
            id = request.POST.get("id")
            title = filmForm.cleaned_data['title_field']
            description = filmForm.cleaned_data['description_field']
            dateCreation = filmForm.cleaned_data['dateCreation_field']
            country = filmForm.cleaned_data['country_field']
            rating = filmForm.clean_rating()
            image = filmForm.cleaned_data['image_field']
            genres = filmForm.cleaned_data['genre_field']

            
            update_data = {
                "title": title,
                "description": description,
                "dateCreation": dateCreation,
                "country": country,
                "rating": rating,
            }

            
            if image:
                fs = FileSystemStorage(location=str(settings.BASE_DIR / "project/static/images"))
                file_type = image.name.split(".")[-1]
                file_name = fs.save(f"{datetime.timestamp(datetime.now())}.{file_type}", image)
                update_data["imageUrl"] = f"/static/images/{file_name}"

            Film.objects.filter(id=id).update(**update_data)
            film = Film.objects.get(id=id)
            film.genre.set(genres)


            return redirect("indexPage")

    return HttpResponseNotAllowed(["POST",])

def deleteFilm(request):
    if(request.method == "POST"):
        id = request.POST.get("id")
        try:
            Film.objects.get(id=id).delete()
        except:
            pass

        return redirect("indexPage")

    return HttpResponseNotAllowed(["POST",])




def createReview(request):
    if request.method == "POST":
        formReview = ReviewForm(request.POST)
        if formReview.is_valid():
            filmId = formReview.cleaned_data['filmId']
            text = formReview.cleaned_data['text_field']
            film = Film.objects.get(id=filmId)
            username = film.next_username()

            Review.objects.create(
                username = username,
                text = text,
                film_id = film.id
            )

            return redirect("getFilm",id=film.id)
    return HttpResponseNotAllowed(["POST",])

def deletedReview(request):
    if request.method == "POST":
        id = request.POST['id']
        filmId = request.POST['filmId']
        try:
            Review.objects.filter(id=id).update(is_deleted=True)
        except:
            pass

        return redirect("getFilm",id=filmId)

    return HttpResponseNotAllowed(["POST",])

def createGenre(request):
    if request.method == "POST":
        formGenre = GenreForm(request.POST)
        if formGenre.is_valid():
            name = formGenre.cleaned_data['name_field']

            Genre.objects.create(
                name=name
            )

            return redirect("genresPage")
    return HttpResponseNotAllowed(["POST",])

def getGenres(request):
    if request.method == "GET":
        genres =  Genre.objects.all()
        genreForm = GenreForm()
        return render(request,"genresPage.html",{"genres":genres, 'genreForm':genreForm})

    return HttpResponseNotAllowed(["GET",])

def deletedGenre(request):
    if request.method=="POST":
        id = request.POST['id']
        try:
            Genre.objects.get(id=id).delete()
        except:
            pass
        return redirect('genresPage')
    return HttpResponseNotAllowed(["POST",])