from rest_framework import serializers
from .models import Account
from rest_framework.validators import UniqueValidator
from .manager import UserManager
class RegisterSerializer(serializers.ModelSerializer):
    username =serializers.CharField( max_length=15, validators=[UniqueValidator(queryset=Account.objects.all())] )
    password=serializers.CharField(write_only=True,min_length=6)
    

    class Meta:
        model= Account
        fields=('username','password')


    object=UserManager

    def create(self, validated_data):
        user=Account.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password']
        )
        return user 