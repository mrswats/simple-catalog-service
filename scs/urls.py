from django.urls import include
from django.urls import path

urlpatterns = [
    path("", include("scs.cataleg.urls", namespace="cataleg")),
    path("__reload__/", include("django_browser_reload.urls")),
]
