from django.urls import path
from .apps import MaterialsConfig
from .views import (LessonCreateAPIView, LessonDestroyAPIViews,
                    LessonListAPIView, LessonRetrieveAPIView,
                    LessonUpdateAPIView)

app_name = MaterialsConfig.name

urlpatterns = [
    path("lessons/create/", LessonCreateAPIView.as_view(), name="lessons_create"),
    path("lessons/list/", LessonListAPIView.as_view(), name="lessons_list"),
    path("lessons/<int:pk>/update/", LessonUpdateAPIView.as_view(), name="lessons_update"),
    path("lessons/<int:pk>/delete/", LessonDestroyAPIViews.as_view(), name="lessons_delete"),
    path("lessons/<int:pk>/", LessonRetrieveAPIView.as_view(), name="lessons_retrieve"),
]
