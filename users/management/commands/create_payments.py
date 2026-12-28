from datetime import date

from django.core.management.base import BaseCommand

from users.models import User, Payment


class Command(BaseCommand):
    help = 'Создание объектов оплаты для тестирования.'

    def handle(self, *args, **kwargs):
        user_1 = User.objects.create(email='example_1@mail.ru', phone='89932569875', city='Moscow')
        user_2 = User.objects.create(email='example_2@mail.ru', phone='89932569876', city='Moscow')
        user_3 = User.objects.create(email='example_3@mail.ru', phone='89932569877', city='Moscow')
        payment_1 = Payment.objects.create(user=user_1, pay_date=date(2026,12,12), payment_amount=500,
                                         payment_method=Payment.CASH)
        payment_2 = Payment.objects.create(user=user_2, pay_date=date(2026,12,12), payment_amount=600,
                                         payment_method=Payment.CASH)
        payment_3 = Payment.objects.create(user=user_3, pay_date=date(2026,12,12), payment_amount=700,
                                         payment_method=Payment.CASH)

        self.stdout.write(self.style.SUCCESS(f'Оплаты: {payment_1},  {payment_2}, {payment_3} успешно зарегистрированы.'))