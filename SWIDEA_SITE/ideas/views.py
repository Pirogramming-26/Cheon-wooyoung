from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Idea, IdeaStar
from .forms import IdeaForm
from django.views.decorators.http import require_POST
from django.http import JsonResponse
from django.db.models import F, Count

def idea_list(request):
    sort = request.GET.get('sort', 'latest')
    ideas = Idea.objects.all()
    
    if sort == 'star':
        ideas = ideas.annotate(
            star_count=Count('stars')
        ).order_by('-star_count', '-created_at', '-pk')

    elif sort == 'title':
        ideas = ideas.order_by('title', 'pk')

    elif sort == 'oldest':
        ideas = ideas.order_by('created_at', 'pk')

    else:
        ideas = ideas.order_by('-created_at', '-pk')

    starred_ideas = set()

    if request.user.is_authenticated:
        starred_ideas = set(
            IdeaStar.objects.filter(
                user=request.user
            ).values_list('idea_id', flat=True)
        )


    context = {
        'ideas': ideas,
        'starred_ideas': starred_ideas,
        'sort': sort,
    }

    return render(request, 'ideas/idea_list.html', context)

def idea_detail(request, pk):
    idea = get_object_or_404(Idea, pk=pk)

    is_starred = False

    if request.user.is_authenticated:
        is_starred = IdeaStar.objects.filter(
            user=request.user,
            idea=idea
        ).exists()

    context = {
        'idea': idea,
        'is_starred': is_starred,
    }

    return render(request, 'ideas/idea_detail.html', context)

@login_required
def idea_create(request):
    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES)

        if form.is_valid():
            idea = form.save(commit=False)
            idea.author = request.user
            idea.save()

            return redirect('idea-detail', pk=idea.pk)

    else:
        form = IdeaForm()

    context = {
        'form': form,
    }

    return render(request, 'ideas/idea_form.html', context)

@login_required
def idea_update(request, pk):
    idea = get_object_or_404(Idea, pk=pk)

    if request.method == 'POST':
        form = IdeaForm(
            request.POST,
            request.FILES,
            instance=idea
        )

        if form.is_valid():
            form.save()
            return redirect('idea-detail', pk=idea.pk)

    else:
        form = IdeaForm(instance=idea)

    context = {
        'form': form,
        'idea': idea,
    }

    return render(request, 'ideas/idea_form.html', context)

@login_required
@require_POST
def idea_delete(request, pk):
    idea = get_object_or_404(Idea, pk=pk)

    idea.delete()

    return redirect('idea-list')


@login_required
@require_POST
def idea_star(request, pk):
    idea = get_object_or_404(Idea, pk=pk)

    star, created = IdeaStar.objects.get_or_create(
        user=request.user,
        idea=idea
    )

    if not created:
        star.delete()

    return JsonResponse({
        'starred': created,
    })

@login_required
@require_POST
def idea_interest(request, pk):
    idea = get_object_or_404(Idea, pk=pk)

    direction = request.POST.get('direction')

    if direction == 'up':
        Idea.objects.filter(pk=pk).update(
            interest=F('interest') + 1
        )

    elif direction == 'down':
        Idea.objects.filter(pk=pk, interest__gt=0).update(
            interest=F('interest') - 1
        )

    else:
        return JsonResponse({'error': '잘못된 요청입니다.'}, status=400)

    idea.refresh_from_db()

    return JsonResponse({
        'interest': idea.interest,
    })