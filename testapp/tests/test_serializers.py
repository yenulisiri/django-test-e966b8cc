from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer


class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_serializer_valid_data(self):
        """Test serializer with valid data."""
        data = {'num1': 10.0, 'num2': 5.0, 'operation': '+'}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_calculation_serializer_invalid_num1_data(self):
        """Test serializer with invalid num1 data."""
        data = {'num1': 'invalid', 'num2': 5.0, 'operation': '+'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num1', serializer.errors)

    def test_calculation_serializer_invalid_num2_data(self):
        """Test serializer with invalid num2 data."""
        data = {'num1': 10.0, 'num2': 'invalid', 'operation': '+'}
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num2', serializer.errors)

    def test_calculation_serializer_divide_by_zero(self):
        """Test serializer validation with division by zero."""
        data = {'num1': 10.0, 'num2': 0.0, 'operation': '/'}
        serializer = CalculationSerializer(data=data)
        with self.assertRaises(ValidationError) as context:
            serializer.validate(data)

        self.assertEqual(str(context.exception), "['Cannot divide by zero.']")

    def test_calculation_serializer_validate_valid_data(self):
        """Test serializer validate method with valid data."""
        data = {'num1': 10.0, 'num2': 5.0, 'operation': '+'}
        serializer = CalculationSerializer()
        validated_data = serializer.validate(data)
        self.assertEqual(validated_data, data)

    def test_calculation_serializer_validate_num1_not_number(self):
        """Test serializer validate method with num1 not a number."""
        data = {'num1': 'abc', 'num2': 5.0, 'operation': '+'}
        serializer = CalculationSerializer()
        with self.assertRaises(ValidationError) as context:
            serializer.validate(data)
        self.assertEqual(str(context.exception), "['num1 must be a number.']")

    def test_calculation_serializer_validate_num2_not_number(self):
        """Test serializer validate method with num2 not a number."""
        data = {'num1': 10.0, 'num2': 'abc', 'operation': '+'}
        serializer = CalculationSerializer()
        with self.assertRaises(ValidationError) as context:
            serializer.validate(data)
        self.assertEqual(str(context.exception), "['num2 must be a number.']")