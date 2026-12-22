from rest_framework.routers import SimpleRouter
from .apps import EducationsConfig
from .views import CourseViewSet

app_name = EducationsConfig.name

router = SimpleRouter()
router.register("courses", CourseViewSet, basename="courses")

urlpatterns = [
]

urlpatterns += router.urls
