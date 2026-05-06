from datetime import date

from django.test import TestCase
from django.urls import reverse

from .models import Student


def make_student(**overrides):
    data = {
        'first_name': 'Asha',
        'last_name': 'Rao',
        'admission_number': 'ADM-001',
        'email': 'asha@example.com',
        'phone': '9876543210',
        'date_of_birth': date(2006, 4, 12),
        'gender': Student.Gender.FEMALE,
        'course': 'Computer Science',
        'year_level': 2,
        'guardian_name': 'Meera Rao',
        'guardian_phone': '9876500000',
        'address': '12 Lake Road',
        'status': Student.Status.ACTIVE,
        'enrolled_on': date(2024, 6, 1),
    }
    data.update(overrides)
    return Student.objects.create(**data)


class StudentModelTests(TestCase):
    def test_full_name_and_absolute_url(self):
        student = make_student()

        self.assertEqual(student.full_name, 'Asha Rao')
        self.assertEqual(student.get_absolute_url(), f'/students/{student.pk}/')


class StudentViewTests(TestCase):
    def test_dashboard_renders_student_metrics(self):
        make_student()

        response = self.client.get(reverse('students:dashboard'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Total Students')
        self.assertContains(response, 'Asha Rao')

    def test_student_list_searches_by_admission_number(self):
        make_student()
        make_student(
            first_name='Ishan',
            last_name='Mehta',
            admission_number='ADM-002',
            email='ishan@example.com',
            course='Business Analytics',
        )

        response = self.client.get(reverse('students:list'), {'q': 'ADM-002'})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Ishan Mehta')
        self.assertNotContains(response, 'Asha Rao')

    def test_student_create_view_persists_record(self):
        response = self.client.post(
            reverse('students:create'),
            {
                'first_name': 'Neha',
                'last_name': 'Patel',
                'admission_number': 'ADM-003',
                'email': 'neha@example.com',
                'phone': '9000000000',
                'date_of_birth': '2007-08-21',
                'gender': Student.Gender.FEMALE,
                'course': 'Physics',
                'year_level': 1,
                'guardian_name': 'Kiran Patel',
                'guardian_phone': '9111111111',
                'address': '45 Garden Street',
                'status': Student.Status.ACTIVE,
                'enrolled_on': '2025-06-15',
            },
        )

        student = Student.objects.get(admission_number='ADM-003')
        self.assertRedirects(response, student.get_absolute_url())
        self.assertEqual(student.full_name, 'Neha Patel')

# Create your tests here.
