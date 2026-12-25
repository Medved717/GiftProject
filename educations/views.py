
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAdminUser
from educations.models import Course
from educations.serializers import CourseSerializer



class CourseViewSet(ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

    def get_permissions(self):
        if self.action == 'create':
            self.permission_classes = (IsAdminUser,)
        elif self.action == 'update':
            self.permission_classes = (IsModer | IsAdminUser,)
        elif self.action == 'retrieve':
            self.permission_classes = (IsModer | IsAdminUser,)
        elif self.action == 'list':
            self.permission_classes = (IsModer | IsAdminUser,)
        elif self.action == 'destroy':
            self.permission_classes = (IsAdminUser,)
        return super().get_permissions()
