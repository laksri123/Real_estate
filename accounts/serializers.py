from rest_framework import serializers
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)    

    class Meta:
      model = User
      fields = ['username', 'email', 'password', 'is_admin', 'is_user']

    def create(self ,validated_data):
      user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            is_admin=validated_data.get('is_admin', False),
            is_user=validated_data.get('is_user', True)
         
      )
      return user

class LoginSerializer(serializers.Serializer):
   username = serializers.CharField()
   password = serializers.CharField(write_only = True)

   def validate(self ,data):
      from django.contrib.auth import authenticate
      user = authenticate(username = data['username'], password= data['password'])
      if not user:
         print("NO such user exists")
      token = RefreshToken.for_user(user)
      return {
         'refersh': str(token),
         'access':str(token.access_token),
         'username': user.username,
         'is_admin': user.is_admin
      }