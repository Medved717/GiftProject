from rest_framework.generics import (CreateAPIView, DestroyAPIView,
                                     ListAPIView, RetrieveAPIView,
                                     UpdateAPIView)
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from materials.models import Lesson
from materials.paginators import LessonPaginations
from materials.serializers import LessonSerializer
from users.permissions import IsModer, IsOwner


class LessonListAPIView(ListAPIView):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = (IsAdminUser | IsModer | IsModer,)
    pagination_class = LessonPaginations


class LessonCreateAPIView(CreateAPIView):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = (IsAdminUser | IsAuthenticated & ~IsModer,)


class LessonRetrieveAPIView(RetrieveAPIView):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = (IsModer | IsAdminUser | IsOwner,)


class LessonUpdateAPIView(UpdateAPIView):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = (IsModer | IsAdminUser | IsOwner,)


class LessonDestroyAPIViews(DestroyAPIView):
    queryset = Lesson.objects.all()
    permission_classes = (IsAdminUser | IsOwner,)
