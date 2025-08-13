from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render,redirect
from .models import task 

# Create your views here.
def todohome(request):
    tasks = task.objects.filter(is_complated=False).order_by('-updated_at')
    completed_tasks = task.objects.filter(is_complated=True)
    context = {
        'tasks': tasks,
        'completed_tasks': completed_tasks,
    }
    return render(request, 'home-todo.html', context)

def taskadd(request):
    task1 = request.POST.get('task')
    task.objects.create(task=task1)
    return redirect('home-todo')

def removetask(request,pk):
    tasks = get_object_or_404(task, pk=pk)
    tasks.delete()
    return redirect('home-todo')


def marktask(request,pk):
    tasks = get_object_or_404(task, pk=pk)
    tasks.is_complated=True
    tasks.save()
    return redirect('home-todo')

def un_marktask(request,pk):
    tasks = get_object_or_404(task, pk=pk)
    tasks.is_complated=False
    tasks.save()
    return redirect('home-todo')

def edit_task(request, pk):
    get_task = get_object_or_404(task, pk=pk)
    if request.method == 'POST':
        new_task = request.POST['task']
        get_task.task = new_task
        get_task.save()
        return redirect('home-todo')
    else:
        context = {
            'get_task': get_task,
        }
        return render(request, 'edit_task.html', context)