import json
from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation


class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculate_url = reverse('calculate')

    def test_calculator_api_view_post_add_positive(self):
        """FR-ADD-POS-001: Perform addition with two positive floating-point numbers"""
        data = {'num1': 5.2, 'num2': 3.1, 'operation': '+'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 8.3)

    def test_calculator_api_view_post_add_mixed_sign_zero(self):
        """FR-ADD-POS-002: Perform addition with mixed sign and zero floating-point numbers"""
        data = {'num1': -7.5, 'num2': 7.5, 'operation': '+'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 0.0)

    def test_calculator_api_view_post_add_invalid_num1(self):
        """FR-ADD-NEG-001: Reject addition request with non-numeric input for num1"""
        data = {'num1': 'invalid_number', 'num2': 5.0, 'operation': '+'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_calculator_api_view_post_add_missing_num2(self):
        """FR-ADD-NEG-002: Reject addition request with a missing required parameter num2"""
        data = {'num1': 10.0, 'operation': '+'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

    def test_calculator_api_view_post_subtract_positive(self):
        """SUB-FR-P-001: Perform standard floating-point subtraction with positive operands"""
        data = {'num1': 10.5, 'num2': 3.2, 'operation': '-'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 7.3)

    def test_calculator_api_view_post_subtract_negative(self):
        """SUB-FR-P-002: Handle subtraction involving negative operands and producing a negative result"""
        data = {'num1': -5.5, 'num2': -2.0, 'operation': '-'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -3.5)

    def test_calculator_api_view_post_subtract_invalid_num1(self):
        """SUB-FR-N-001: Reject non-numeric input for operands"""
        data = {'num1': 'invalid_number', 'num2': 3.2, 'operation': '-'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_calculator_api_view_post_subtract_missing_num2(self):
        """SUB-FR-N-002: Reject requests with a missing required operand"""
        data = {'num1': 10.5, 'operation': '-'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

    def test_calculator_api_view_post_multiply_positive(self):
        """FR-MUL-001: Perform basic positive floating-point multiplication"""
        data = {'num1': 2.5, 'num2': 3.0, 'operation': '*'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 7.5)

    def test_calculator_api_view_post_multiply_negative_zero(self):
        """FR-MUL-002: Handle multiplication with negative numbers and zero"""
        data = {'num1': -5.0, 'num2': 0.0, 'operation': '*'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 0.0)

    def test_calculator_api_view_post_multiply_invalid_num1(self):
        """FR-MUL-003: Reject non-numeric input for operands"""
        data = {'num1': 'abc', 'num2': 5.0, 'operation': '*'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_calculator_api_view_post_multiply_missing_num2(self):
        """FR-MUL-004: Reject requests with missing required operand"""
        data = {'num1': 10.0, 'operation': '*'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

    def test_calculator_api_view_post_divide_positive(self):
        """DIV-POS-001: Perform standard floating-point division"""
        data = {'num1': 10.0, 'num2': 2.5, 'operation': '/'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 4.0)

    def test_calculator_api_view_post_divide_zero(self):
        """DIV-POS-002: Perform division resulting in zero"""
        data = {'num1': 0.0, 'num2': -5.5, 'operation': '/'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 0.0)

    def test_calculator_api_view_post_divide_by_zero(self):
        """DIV-NEG-001: Reject division by zero"""
        data = {'num1': 15.7, 'num2': 0.0, 'operation': '/'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], "Cannot divide by zero.")

    def test_calculator_api_view_post_divide_invalid_num2(self):
        """DIV-NEG-002: Reject non-numeric input for denominator"""
        data = {'num1': 50.0, 'num2': 'invalid_text', 'operation': '/'}
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

    def test_calculator_api_view_get(self):
        """Test GET request to retrieve calculations."""
        Calculation.objects.create(num1=1.0, num2=2.0, operation='+', result=3.0)
        response = self.client.get(self.calculate_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['num1'], 1.0)
        self.assertEqual(response.data[0]['num2'], 2.0)
        self.assertEqual(response.data[0]['operation'], '+')
        self.assertEqual(response.data[0]['result'], 3.0)