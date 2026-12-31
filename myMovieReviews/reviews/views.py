from django.shortcuts import render, get_object_or_404
from .models import Review, Director

def review_list(request):
    reviews = Review.objects.all()

    genre = request.GET.get('genre', '')
    sort = request.GET.get('sort', '')

    if genre:
        reviews = reviews.filter(genre=genre)

    if sort == 'title':
        reviews = reviews.order_by('title')
    elif sort == 'rating':
        reviews = reviews.order_by('-rating')
    elif sort == 'runtime':
        reviews = reviews.order_by('runtime')

    
    context = {
        'reviews': reviews,
        'genres': Review.GENRE_CHOICES,
        'genre': genre,
        'sort': sort,
    }

    return render(request, 'reviews/review_list.html', context)

def review_detail(request, pk):
    review = get_object_or_404(Review, pk=pk)

    hours = review.runtime // 60
    minutes = review.runtime % 60

    context = {
        'review': review,
        'hours': hours,
        'minutes': minutes,
    }

    return render(request, 'reviews/review_detail.html', context)

def director_detail(request, pk):
    director = get_object_or_404(Director, pk=pk)
    reviews = director.reviews.all()

    context = {
        'director': director,
        'reviews': reviews,
    }

    return render(request, 'reviews/director_detail.html', context)