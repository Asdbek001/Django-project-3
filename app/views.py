from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Project

# Loyihalar ro'yxati
class ProjectListView(ListView):
    model = Project
    template_name = 'myapp/index.html'
    context_object_name = 'projects'

# Batafsil ma'lumot
class ProjectDetailView(DetailView):
    model = Project
    template_name = 'myapp/detail.html'
    context_object_name = 'project'

# Yangi loyiha qo'shish
class ProjectCreateView(CreateView):
    model = Project
    template_name = 'myapp/project_form.html'
    success_url = reverse_lazy('portfolio_home')

# Tahrirlash
class ProjectUpdateView(UpdateView):
    model = Project
    fields = ['title', 'owner_name', 'short_info', 'image']
    template_name = 'myapp/project_form.html'
    success_url = reverse_lazy('portfolio_home')

# O'chirish
class ProjectDeleteView(DeleteView):
    model = Project
    template_name = 'myapp/project_confirm_delete.html'
    success_url = reverse_lazy('portfolio_home')