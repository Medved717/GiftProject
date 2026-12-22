from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("educations/", include("educations.urls", namespace="educations")),
    path("materials/", include("materials.urls", namespace="materials")),
    path("users/", include("materials.urls", namespace="users")),
]
