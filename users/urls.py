from django.urls import path
from rest_framework.routers import SimpleRouter

from educations.views import PaymentViewSet
from .apps import UsersConfig


app_name = UsersConfig.name

router = SimpleRouter()
router.register('payments/', PaymentViewSet.as_view, 'payments')

urlpatterns = [

]

urlpatterns += router.urls