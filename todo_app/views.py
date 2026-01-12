from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo

def todo_list(request):
    if request.method == 'POST':
        task = request.POST.get('task')
        if task:
            Todo.objects.create(title=task)
        return redirect('/')

    tasks = Todo.objects.all()
    return render(request, 'todo/todo.html', {'tasks': tasks})


def complete_task(request, id):
    task = get_object_or_404(Todo, id=id)
    task.completed = True
    task.save()
    return redirect('/')


def delete_task(request, id):
    task = get_object_or_404(Todo, id=id)
    task.delete()
    return redirect('/')


def update_task(request, id):
    task = get_object_or_404(Todo, id=id)

    if request.method == 'POST':
        task.title = request.POST.get('task')
        task.save()
        return redirect('/')

    return render(request, 'todo/update.html', {'task': task})


