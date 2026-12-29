from rest_framework.serializers import ModelSerializer
from rest_framework.fields import SerializerMethodField
from educations.models import Course
from materials.serializers import LessonSerializer
from users.models import Payment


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
        return instance.user.payments

    def create(self, validated_data):
        validated_data['owner'] = self.context['request'].user
        return Course.objects.create(**validated_data)
