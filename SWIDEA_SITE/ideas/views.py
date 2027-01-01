from django.shortcuts import render
from .models import Idea


def idea_list(request):
    ideas = Idea.objects.all()

    context = {
        'ideas': ideas,
    }

    return render(request, 'ideas/idea_list.html', context)