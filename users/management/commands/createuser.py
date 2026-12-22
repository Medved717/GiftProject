from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        User = get_user_model()
        user = User.objects.create(
            email='user@mail.ru'
        )

        user.set_password('qwe123')
        user.is_active = True
        user.is_superuser = False
        user.is_staff = False
        user.save()
        self.stdout.write(self.style.SUCCESS(f'Пользователь: {user.email} успешно зарегистрирован.'))
