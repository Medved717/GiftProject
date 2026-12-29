from rest_framework.serializers import ModelSerializer
from rest_framework.fields import SerializerMethodField
from educations.models import Course
from materials.serializers import LessonSerializer
from users.models import Payment, Subscription


class CourseSerializer(ModelSerializer):
    count_lesson = SerializerMethodField()
    lessons_list = LessonSerializer(source='lessons', read_only=True, many=True)
    subscription = SerializerMethodField(read_only=True)

    class Meta:
        model = Course
        fields = '__all__'

    def get_count_lesson(self, instance):
        return instance.lessons.count()

    def get_subscription(self, instance):
        user = self.context['request'].user
        if not user.is_authenticated:
            return False
        else:
            return Subscription.objects.filter(user=user, course=instance.pk).exists()


    def create(self, validated_data):
        validated_data['owner'] = self.context['request'].user
        return Course.objects.create(**validated_data)
