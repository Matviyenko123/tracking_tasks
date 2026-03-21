from django.shortcuts import render
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from .models import Task
from django.urls import reverse_lazy
from .forms import TaskForm
# Create your views here.

class TaskListViev(ListView):
    model = Task
    context_object_name = "tasks"
    template_name = "task/task_list.html"

class TaskDetailView(DetailView):
    model = Task
    context_object_name = "task"
    template_name = "task/task_detail.html"

class TaskCreateView(CreateView):
    model = Task
    template_name = "task/task_form.html"
    form_class = TaskForm
    success_url = reverse_lazy("task-list")

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)
    
class TaskUpdateView(UpdateView):
    model = Task
    template_name = "task/task_form.html"
    form_class = TaskForm
    success_url = reverse_lazy("task-list")

class TaskDeleteView(DeleteView):
    model = Task
    template_name = "task/task_delete.html"
    success_url = reverse_lazy("task-list")
    
