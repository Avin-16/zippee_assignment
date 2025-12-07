# accounts/serializers.py
from django.contrib.auth import authenticate, password_validation, get_user_model
from rest_framework import serializers
from django.utils import timezone

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['email', 'password', 'name']
    
    def create(self, validated_data):
        user = User.objects.create(email = validated_data['email'], 
                                   name = validated_data['name'],                                    
                                   )
        user.set_password(validated_data['password'])
        user.save()
        return user
    
class LoginSerializerData(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['email','name']