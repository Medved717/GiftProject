from rest_framework.serializers import ModelSerializer
from materials.models import Lesson
from materials.validators import InvalidLinkValidator


class LessonSerializer(ModelSerializer):
    class Meta:
        model = Lesson
        fields = "__all__"
        validators = [[InvalidLinkValidator('link_on_video')]]

    def create(self, validated_data):
        validated_data['owner'] = self.context['request'].user
        return Lesson.objects.create(**validated_data)
