from rest_framework.test import APITestCase, APIClient
from django.urls import reverse
from task_manager.models import Task


class TaskAPITests(APITestCase):
	def setUp(self):
		self.client = APIClient()
		# create a sample task
		self.task = Task.objects.create(
			title="Initial Task",
			description="Initial description",
			is_completed=False,
			status="pending",
		)

	def test_create_task(self):
		url = "/task_manager/create_task/"
		payload = {
			"title": "New Task",
			"description": "New desc",
			"is_completed": False,
			"status": "pending",
		}
		resp = self.client.post(url, data=payload, format="json")
		self.assertEqual(resp.status_code, 201)
		self.assertEqual(resp.data["title"], payload["title"])

	def test_get_all_tasks_paginated(self):
		url = "/task_manager/all_task/"
		# create additional tasks to ensure pagination works
		for i in range(3):
			Task.objects.create(title=f"Task {i}", description="x", status="pending")
		resp = self.client.get(url)
		self.assertEqual(resp.status_code, 200)
		# paginated response contains 'results' key
		self.assertIn("results", resp.data)
		self.assertIsInstance(resp.data["results"], list)

	def test_get_task_by_id(self):
		url = f"/task_manager/get_task/{self.task.id}/"
		resp = self.client.get(url)
		self.assertEqual(resp.status_code, 200)
		self.assertEqual(str(self.task.id), str(resp.data.get("id")))

	def test_update_task(self):
		url = f"/task_manager/update_task/{self.task.id}/"
		payload = {"title": "Updated Title", "status": "in_progress"}
		resp = self.client.put(url, data=payload, format="json")
		self.assertEqual(resp.status_code, 200)
		# verify updated data returned
		self.assertEqual(resp.data["updated_data"]["title"], payload["title"])
		self.assertEqual(resp.data["updated_data"]["status"], payload["status"])

	def test_delete_task(self):
		# create a task to delete
		t = Task.objects.create(title="to delete", description="x")
		url = f"/task_manager/delete_task/{t.id}/"
		resp = self.client.delete(url)
		self.assertEqual(resp.status_code, 200)
		self.assertEqual(resp.data["response"], "Task Deleted")
		# ensure it no longer exists
		self.assertFalse(Task.objects.filter(id=t.id).exists())
