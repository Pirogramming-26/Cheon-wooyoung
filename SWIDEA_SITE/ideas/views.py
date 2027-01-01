from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Idea
from .forms import IdeaForm
from django.views.decorators.http import require_POST

def idea_list(request):
    ideas = Idea.objects.all()

    context = {
        'ideas': ideas,
    }

    return render(request, 'ideas/idea_list.html', context)

def idea_detail(request, pk):
    idea = get_object_or_404(Idea, pk=pk)

    context = {
        'idea': idea,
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