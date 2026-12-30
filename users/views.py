from rest_framework import filters
from rest_framework.generics import ListAPIView, CreateAPIView, get_object_or_404
from users.models import Subscription, Pay
from educations.models import Course
from users.models import Payment, User
from users.serializers import PaymentSerializer, UserSerializer, PaySerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from users.services import create_stripe_price, create_stripe_session


class PaymentListAPIView(ListAPIView):
    """Эндпоинт списка платежей (Generic)."""

    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    filter_backends = (DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter)
    filterset_fields = ('payment_method', 'paid_course', 'paid_lesson')
    ordering_fields = ['pay_date']


class PaymentCreateAPIView(CreateAPIView):
    """Эндпоинт создания платежа (Generic)."""

    serializer_class = PaymentSerializer
    ordering_fields = ['pay_date']


class UserAPICreateView(CreateAPIView):
    """Эндпоинт создания пользователя (Generic)."""

    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = (AllowAny,)


class SubscriptionAPIVIEW(APIView):
    """Эндпоинт создания/удаления подписки (Generic)."""

    permission_classes = [IsAuthenticated]

    def post(self, *args, **kwargs):
        user = self.request.user
        course_id = self.request.data.get('course')
        course_item = get_object_or_404(Course, pk=course_id)

        subs_items = user.subscriptions.filter(course__pk=course_id)

        if subs_items.exists():
            subs_items.delete()
            message = 'Подписка удалена'

        else:
            message = 'Подписка оформлена'
            Subscription.objects.create(user=user, course=course_item)

        return Response({'message': message})


class PayAPICreateView(CreateAPIView):
    queryset = Pay.objects.all()
    serializer_class = PaySerializer

    def perform_create(self, serializer):
        payment = serializer.save(user=self.request.user)
        price = create_stripe_price(payment.amount)
        session_id, link_on_pay = create_stripe_session(price)
        payment.session_id = session_id
        payment.link_on_pay = link_on_pay
        payment.save()



