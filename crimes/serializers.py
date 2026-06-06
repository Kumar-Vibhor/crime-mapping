from rest_framework import serializers
from .models import Crimei

class serializer(serializers.ModelSerializer):

    class Meta :
        model = Crimei
        fields = '__all__'
