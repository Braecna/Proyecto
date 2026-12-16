from types import SimpleNamespace
from unittest.mock import Mock, patch

from django.contrib.auth.models import AnonymousUser, Permission
from django.core.exceptions import PermissionDenied
from django.http import HttpResponse
from django.test import TestCase
from django.test import RequestFactory, SimpleTestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView
from rest_framework.test import APIRequestFactory, force_authenticate

from .urls import enrutador, urlpatterns


class LoginByEmailTests(TestCase):
    def test_login_accepts_email_when_username_is_different(self):
        user_model = get_user_model()
        user_model.objects.create_user(
            username='juan',
            email='juan@gmail.com',
            password='test-password-123',
        )

        response = self.client.post(reverse('login'), {
            'email': 'juan@gmail.com',
            'password': 'test-password-123',
        })

        self.assertRedirects(response, reverse('inicio'))


class ModelPermissionTests(SimpleTestCase):
    def test_html_views_require_permission_for_their_model_and_operation(self):
        operations = (
            (CreateView, 'add'),
            (UpdateView, 'change'),
            (DeleteView, 'delete'),
            (ListView, 'view'),
            (DetailView, 'view'),
        )
        for pattern in urlpatterns:
            view_class = getattr(pattern.callback, 'view_class', None)
            if not view_class or not getattr(view_class, 'model', None):
                continue
            model = view_class.model
            if model._meta.app_label != 'cursos_app':
                continue
            operation = next(action for base, action in operations if issubclass(view_class, base))
            permission = f'cursos_app.{operation}_{model._meta.model_name}'
            with self.subTest(view=view_class.__name__):
                user = SimpleNamespace(is_authenticated=True, has_perms=Mock(return_value=False))
                request = RequestFactory().get('/')
                request.user = user
                with patch.object(view_class, 'get', return_value=HttpResponse('ok')):
                    with self.assertRaises(PermissionDenied):
                        view_class.as_view()(request)
                    user.has_perms.assert_called_with((permission,))
                    user.has_perms.return_value = True
                    self.assertEqual(view_class.as_view()(request).status_code, 200)

    def test_html_views_redirect_anonymous_users(self):
        view_class = next(
            pattern.callback.view_class for pattern in urlpatterns
            if getattr(pattern.callback, 'view_class', None)
            and getattr(pattern.callback.view_class, 'model', None)
            and pattern.callback.view_class.model._meta.app_label == 'cursos_app'
        )
        request = RequestFactory().get('/')
        request.user = AnonymousUser()
        self.assertEqual(view_class.as_view()(request).status_code, 302)

    def test_api_viewsets_require_permission_for_each_method(self):
        operations = (
            ('get', 'list', 'view'),
            ('head', 'list', 'view'),
            ('post', 'create', 'add'),
            ('put', 'update', 'change'),
            ('patch', 'partial_update', 'change'),
            ('delete', 'destroy', 'delete'),
        )
        for _, view_class, _ in enrutador.registry:
            model = view_class.queryset.model
            for method, handler, operation in operations:
                permission = f'cursos_app.{operation}_{model._meta.model_name}'
                with self.subTest(view=view_class.__name__, method=method):
                    user = SimpleNamespace(is_authenticated=True, has_perms=Mock(return_value=False))
                    request = getattr(APIRequestFactory(), method)('/')
                    force_authenticate(request, user=user)
                    with patch.object(view_class, handler, return_value=HttpResponse('ok')):
                        response = view_class.as_view({method: handler})(request)
                        self.assertEqual(response.status_code, 403)
                        user.has_perms.assert_called_with([permission])
                        user.has_perms.return_value = True
                        request = getattr(APIRequestFactory(), method)('/')
                        force_authenticate(request, user=user)
                        response = view_class.as_view({method: handler})(request)
                        self.assertEqual(response.status_code, 200)

    def test_api_viewsets_reject_anonymous_users(self):
        for _, view_class, _ in enrutador.registry:
            with self.subTest(view=view_class.__name__):
                request = APIRequestFactory().get('/')
                response = view_class.as_view({'get': 'list'})(request)
                self.assertIn(response.status_code, (401, 403))


class ModelPermissionIntegrationTests(TestCase):
    def test_real_user_permissions_are_enforced_for_html_and_api(self):
        user = get_user_model().objects.create_user(username='permisos')
        self.client.force_login(user)
        html_url = reverse('lista_categoria')
        api_url = reverse('categoria-list')
        self.assertEqual(self.client.get(html_url).status_code, 403)
        self.assertEqual(self.client.get(api_url).status_code, 403)

        user.user_permissions.add(Permission.objects.get(
            content_type__app_label='cursos_app', codename='view_categoria',
        ))
        self.assertEqual(self.client.get(html_url).status_code, 200)
        self.assertEqual(self.client.get(api_url).status_code, 200)
        self.assertEqual(self.client.post(api_url, {'n_categoria': 'Prueba'}).status_code, 403)

        user.user_permissions.add(Permission.objects.get(
            content_type__app_label='cursos_app', codename='add_categoria',
        ))
        self.assertEqual(self.client.post(api_url, {'n_categoria': 'Prueba'}).status_code, 201)
