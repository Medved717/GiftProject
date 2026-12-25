from django.urls import path

from materials.views import LessonCreateAPIView, LessonListAPIView
from .apps import UsersConfig

app_name = UsersConfig.name

urlpatterns = [
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/', TokenObtainPairView.as_view(permission_classes=(AllowAny,)), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(permission_classes=(AllowAny,)), name='token_refresh'),
    path("payments_list/", LessonListAPIView.as_view(), name="payments_list"),
]

