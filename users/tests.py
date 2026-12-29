from rest_framework import status
from rest_framework.test import APITestCase
from django.urls import reverse
from educations.models import Course
from materials.models import Lesson
from users.models import Subscription
from users.models import User


class SubscriptionsTests(APITestCase):

    def setUp(self):
        self.user = User.objects.create(email='test@test.ru', is_staff=True)
        self.client.force_authenticate(user=self.user)
        self.course = Course.objects.create(title='Python разработчик',
                                                   description='Курс по изучению языка программирования python.')

    def test_subscription(self):
        url = reverse('users:subscription')
        data = {
            'course': self.course.pk
        }

        response = self.client.post(url, data)
        print(response)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(Subscription.objects.filter(user=self.user, course=self.course)),1)

        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(Subscription.objects.filter(user=self.user, course=self.course)), 0)
