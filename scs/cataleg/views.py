from django.views.generic.edit import CreateView
from django.views.generic.list import ListView

from scs.cataleg import models


class ProjectListView(ListView):
    model = models.Projecte
    template_name = "cataleg/index.html"


class CreateProjectView(CreateView):
    template_name = "cataleg/add_project.html"
