from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

class PortfolioCRUDTests(APITestCase):
    def test_public_read_and_staff_crud(self):
        url = '/api/projects/'
        payload = {'title':'Example','description':'Test project','tags':['Vue'],'impact':'Example impact'}
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertEqual(self.client.post(url, payload, format='json').status_code, 403)
        staff = get_user_model().objects.create_user(username='editor', password='test-only-password', is_staff=True)
        self.client.force_login(staff)
        created = self.client.post(url, payload, format='json')
        self.assertEqual(created.status_code, 201)
        detail = f"{url}{created.data['id']}/"
        self.assertEqual(self.client.get(detail).status_code, 200)
        self.assertEqual(self.client.patch(detail, {'title':'Updated'}, format='json').status_code, 200)
        self.assertEqual(self.client.get(detail).data['title'], 'Updated')
        self.assertEqual(self.client.delete(detail).status_code, 204)
        self.assertEqual(self.client.get(detail).status_code, 404)
