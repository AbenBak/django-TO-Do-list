from rest_framework import serializers
from .models import To_do,User
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username','email']  
class To_do_serializer(serializers.ModelSerializer):
    user = UserSerializer()  
    class Meta:
        model = To_do
        fields = ['title', 'descript', 'date', 'until', 'important', 'user']