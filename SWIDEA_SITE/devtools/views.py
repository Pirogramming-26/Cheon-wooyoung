from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .models import DevTool
from .forms import DevToolForm


def devtool_list(request):
    devtools = DevTool.objects.all()

    context = {
        'devtools': devtools,
    }

    return render(request, 'devtools/devtool_list.html', context)


def devtool_detail(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    ideas = devtool.ideas.all()

    context = {
        'devtool': devtool,
        'ideas': ideas,
    }

    return render(request, 'devtools/devtool_detail.html', context)


@login_required
def devtool_create(request):
    if request.method == 'POST':
        form = DevToolForm(request.POST)

        if form.is_valid():
            devtool = form.save()
            return redirect('devtool-detail', pk=devtool.pk)

    else:
        form = DevToolForm()

    context = {
        'form': form,
    }

    return render(request, 'devtools/devtool_form.html', context)


@login_required
def devtool_update(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)

    if request.method == 'POST':
        form = DevToolForm(request.POST, instance=devtool)

        if form.is_valid():
            form.save()
            return redirect('devtool-detail', pk=devtool.pk)

    else:
        form = DevToolForm(instance=devtool)

    context = {
        'form': form,
        'devtool': devtool,
    }

    return render(request, 'devtools/devtool_form.html', context)


@login_required
@require_POST
def devtool_delete(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    devtool.delete()

    return redirect('devtool-list')