from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import TaskForm
from .models import Task


def task_list(request):
    tasks = Task.objects.all()
    return render(request, 'tasks/task_list.html', {'tasks': tasks})


def home(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = TaskForm()

    tasks_by_day = {day: [] for day, _ in Task.DAY_CHOICES}
    for task in Task.objects.order_by('id'):
        if task.day in tasks_by_day:
            tasks_by_day[task.day].append(task)

    return render(request, 'tasks/home.html', {
        'form': form,
        'tasks_by_day': tasks_by_day,
    })


@require_POST
def delete_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    task.delete()
    return redirect('home')


@require_POST
def mark_as_done(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    task.is_done = True
    task.save(update_fields=['is_done'])
    return redirect('home')
