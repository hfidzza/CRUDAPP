from django.shortcuts import render, redirect
from .models import Task
from .forms import TaskForm

def crud_app_list(request):
    tasks = Task.objects.all().order_by('-created_at') # READ: Ambil semua data tugas

    if request.method == 'POST':
        # CREATE: Jika metode adalah POST, proses form
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('crud_app_list') # Redirect ke halaman yang sama
    else:
        # Jika metode adalah GET, tampilkan form kosong
        form = TaskForm()

    context = {
        'tasks': tasks,     # List data yang akan di-loop di template
        'form': form,       # Form untuk membuat tugas baru
        'total_tasks': tasks.count()
    }

    return render(request, 'crud_app/list.html', context)

# Create your views here.
