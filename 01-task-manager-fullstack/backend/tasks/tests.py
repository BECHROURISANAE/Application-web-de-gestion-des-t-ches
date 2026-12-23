from django.test import TestCase
from rest_framework.test import APIClient
from .models import Task
class TaskApiTests(TestCase):
 def setUp(self): self.client=APIClient()
 def test_create_and_list(self):
  r=self.client.post("/api/tasks/",{"title":"Préparer le portfolio","status":"todo"},format="json")
  self.assertEqual(r.status_code,201); self.assertEqual(Task.objects.count(),1)
  self.assertEqual(self.client.get("/api/tasks/").status_code,200)
 def test_short_title_is_rejected(self):
  r=self.client.post("/api/tasks/",{"title":"ok"},format="json"); self.assertEqual(r.status_code,400)
