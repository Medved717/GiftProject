
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from educations.models import Course
from educations.paginators import CoursePaginations
from educations.serializers import CourseSerializer
from users.permissions import IsModer, IsOwner


class CourseViewSet(ModelViewSet):
    """Эндпоинт курсов (ViewSet)."""

    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    pagination_class = CoursePaginations

    def get_permissions(self):
        if self.action == 'create':
            self.permission_classes = (IsAdminUser | IsAuthenticated & ~IsModer,)
        elif self.action == 'update':
            self.permission_classes = (IsModer | IsAdminUser | IsOwner,)
        elif self.action == 'retrieve':
            self.permission_classes = (IsModer | IsAdminUser | IsOwner,)
        elif self.action == 'list':
            self.permission_classes = (IsModer | IsAdminUser | IsOwner,)
        elif self.action == 'destroy':
            self.permission_classes = (IsAdminUser | IsOwner,)
        return super().get_permissions()
