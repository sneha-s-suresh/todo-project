from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

from .models import Task
from .forms import SignUpForm, TaskForm


def home(request):
    return render(request, 'todoapp/home.html')


def about(request):
    return render(request, 'todoapp/about.html')


def signup_view(request):

    if request.method == 'POST':

        form = SignUpForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect('task_list')

    else:

        form = SignUpForm()

    return render(
        request,
        'registration/signup.html',
        {'form': form}
    )


@login_required
def task_list(request):

    search_query = request.GET.get('search', '')
    status_filter = request.GET.get('status', 'all')

    tasks = Task.objects.filter(user=request.user)

    if search_query:
        tasks = tasks.filter(title__icontains=search_query)

    if status_filter == 'completed':
        tasks = tasks.filter(completed=True)

    elif status_filter == 'pending':
        tasks = tasks.filter(completed=False)

    tasks = tasks.order_by('-created_at')

    total_tasks = Task.objects.filter(user=request.user).count()
    completed_tasks = Task.objects.filter(
        user=request.user,
        completed=True
    ).count()

    pending_tasks = Task.objects.filter(
        user=request.user,
        completed=False
    ).count()

    context = {
        'tasks': tasks,
        'search_query': search_query,
        'status_filter': status_filter,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
    }

    return render(
        request,
        'todoapp/task_list.html',
        context
    )
@login_required
def create_task(request):

    if request.method == 'POST':

        form = TaskForm(request.POST)

        if form.is_valid():

            task = form.save(commit=False)

            task.user = request.user

            task.save()

            return redirect('task_list')

    else:

        form = TaskForm()

    return render(
        request,
        'todoapp/task_form.html',
        {'form': form}
    )


@login_required
def update_task(request, pk):

    task = get_object_or_404(
        Task,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        form = TaskForm(request.POST, instance=task)

        if form.is_valid():

            form.save()

            return redirect('task_list')

    else:

        form = TaskForm(instance=task)

    return render(
        request,
        'todoapp/task_form.html',
        {
            'form': form,
            'task': task
        }
    )


@login_required
def delete_task(request, pk):

    task = get_object_or_404(
        Task,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        task.delete()

        return redirect('task_list')

    return render(
        request,
        'todoapp/task_confirm_delete.html',
        {'task': task}
    )