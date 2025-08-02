from django.urls import path

from scs.cataleg import views

urlpatterns = [
    path("", views.ProjectListView.as_view(), name="projects-list"),
    path("create/", views.CreateProjectView.as_view(), name="projects-create"),
]

app_name = "cataleg"
