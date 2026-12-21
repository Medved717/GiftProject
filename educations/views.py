
from rest_framework.viewsets import ModelViewSet

from educations.models import Course
from educations.serializers import CourseSerializer, LessonSerializer


class CourseViewSet(ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer



