from django.test import TestCase
from django.urls import reverse


class StudentCRUDTests(TestCase):
    def test_add_student(self):
        from .models import Student

        response = self.client.post(reverse('add_student'), {
            'name': 'Alice',
            'email': 'alice@example.com',
            'course': 'Math',
            'marks': 91,
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Student.objects.filter(name='Alice').exists())

    def test_edit_student(self):
        from .models import Student

        student = Student.objects.create(name='Bob', email='bob@example.com', course='Physics', marks=78)
        response = self.client.post(reverse('edit_student', args=[student.id]), {
            'name': 'Robert',
            'email': 'robert@example.com',
            'course': 'Physics',
            'marks': 85,
        })
        self.assertEqual(response.status_code, 302)
        student.refresh_from_db()
        self.assertEqual(student.name, 'Robert')
        self.assertEqual(student.marks, 85)

    def test_delete_student(self):
        from .models import Student

        student = Student.objects.create(name='Charlie', email='charlie@example.com', course='Chemistry', marks=82)
        response = self.client.post(reverse('delete_student', args=[student.id]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Student.objects.filter(id=student.id).exists())

