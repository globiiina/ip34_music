from django.shortcuts import render,redirect
from .models import Genre
from .forms import GenreForm


def main(request):
    return render(request,"index.html")
# Create your viws here.
def genres(request):
        genres = Genre.objects.all()
        return render(request, "genres.html", {"genres":genres})

def add_genre(request):
    if request.method == "POST":
        genre = GenreForm(request.POST)
        if genre.is_valid():
           genre.save()
        return redirect('/genres')
    else:
        genreform = GenreForm()
        return render(request, "add_genre.html",{'form': genreform})
    
def edit_genre(request,id_genre):
     g = Genre.objects.get(id=id_genre)
     if request.method == "POST":
            genre = GenreForm(request.POST, instance=g)
            if genre.is_valid():
               genre.save()
            return redirect('/genres')
     else:
          genreform =GenreForm(instance=g)
          return render(request,"add_genre.html",{'form': genreform})
     
def delete_genre(request,id_genre):
     genre = Genre.objects.get(id_genre):
     genre.delete()
     return HttpResponseRedirect ("/genre")
    


