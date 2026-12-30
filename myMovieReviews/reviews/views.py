from django.shortcuts import render, get_object_or_404
from .models import Review, Director

def review_list(request):
    reviews = Review.objects.all()

    context = {
        'reviews': reviews,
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