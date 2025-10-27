from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation


class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = '__all__'

    def validate(self, data):
        """
        Check that num1 and num2 are valid numbers.
        """
        if not isinstance(data['num1'], (int, float)):
            raise serializers.ValidationError("num1 must be a number.")
        if not isinstance(data['num2'], (int, float)):
            raise serializers.ValidationError("num2 must be a number.")

        if data['operation'] == '/' and data['num2'] == 0:
            raise serializers.ValidationError("Cannot divide by zero.")
        return data