from rest_framework import serializers
from app1.models import Student

class StudentSerializer(serializers.Serializer):
    id=serializers.IntegerField(read_only=True)
    name=serializers.CharField()
    place=serializers.CharField()
    email=serializers.CharField()

    def validate_name(self, value):
        if len(value)<3:
            # raise ValueError
            raise serializers.ValidationError('name is too short')
        else:
            return value

class StudentModelSerializer(serializers.ModelSerializer):
    id=serializers.IntegerField(read_only=True)
    class Meta:
        model=Student
        fields="__all__"