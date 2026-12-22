from django.test import Client, TestCase
from django.urls import reverse

from .models import Task


class TaskViewsTests(TestCase):
    def setUp(self):
        self.task = Task.objects.create(title='Read chapter one', day='Tuesday', category='Study')
        self.home = reverse('home')
        self.done = reverse('mark_as_done', args=[self.task.pk])
        self.delete = reverse('delete_task', args=[self.task.pk])

    def test_home_groups_tasks_by_day(self):
        response = self.client.get(self.home)

        self.assertContains(response, 'Read chapter one')
        self.assertEqual(list(response.context['tasks_by_day']), [day for day, _ in Task.DAY_CHOICES])
        self.assertEqual(response.context['tasks_by_day']['Tuesday'], [self.task])
        self.assertEqual(response.context['tasks_by_day']['Monday'], [])

    def test_create_task(self):
        response = self.client.post(self.home, {
            'title': 'Buy milk', 'day': 'Saturday', 'category': 'Personal',
        })

        self.assertRedirects(response, self.home)
        task = Task.objects.get(title='Buy milk')
        self.assertEqual(task.day, 'Saturday')
        self.assertFalse(task.is_done)

    def test_invalid_task_shows_errors(self):
        response = self.client.post(self.home, {
            'title': '', 'day': 'Saturday', 'category': 'Personal',
        })

        self.assertContains(response, 'This field is required.')
        self.assertEqual(Task.objects.count(), 1)

    def test_get_does_not_modify_tasks(self):
        self.assertEqual(self.client.get(self.done).status_code, 405)
        self.assertEqual(self.client.get(self.delete).status_code, 405)
        self.task.refresh_from_db()
        self.assertFalse(self.task.is_done)

    def test_complete_and_delete_task(self):
        self.assertRedirects(self.client.post(self.done), self.home)
        self.task.refresh_from_db()
        self.assertTrue(self.task.is_done)

        self.assertRedirects(self.client.post(self.delete), self.home)
        self.assertFalse(Task.objects.filter(pk=self.task.pk).exists())

    def test_missing_task_returns_404(self):
        self.assertEqual(self.client.post(reverse('delete_task', args=[self.task.pk + 1])).status_code, 404)

    def test_task_actions_require_csrf_token(self):
        client = Client(enforce_csrf_checks=True)
        client.get(self.home)

        self.assertEqual(client.post(self.done).status_code, 403)
        self.assertEqual(client.post(self.delete).status_code, 403)
        token = client.cookies['csrftoken'].value
        self.assertRedirects(client.post(self.done, {'csrfmiddlewaretoken': token}), self.home)
        self.task.refresh_from_db()
        self.assertTrue(self.task.is_done)
