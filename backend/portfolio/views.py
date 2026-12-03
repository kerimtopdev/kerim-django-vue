from django.contrib.auth import authenticate, login, logout
from django.views.decorators.csrf import ensure_csrf_cookie, csrf_protect
from django.http import JsonResponse
from django.views.decorators.http import require_POST, require_GET
from rest_framework import viewsets, permissions
from . import models, serializers
import json

class PublicReadStaffWrite(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.method in permissions.SAFE_METHODS or bool(request.user and request.user.is_staff)

@ensure_csrf_cookie
@require_GET
def session(request):
    return JsonResponse({'authenticated': request.user.is_authenticated, 'staff': request.user.is_staff})

@require_POST
@csrf_protect
def sign_in(request):
    try:
        data = json.loads(request.body)
        user = authenticate(request, username=data.get('username'), password=data.get('password'))
    except (ValueError, AttributeError):
        return JsonResponse({'error':'Invalid request'}, status=400)
    if not user or not user.is_staff:
        return JsonResponse({'error':'Invalid staff credentials'}, status=403)
    login(request, user)
    return JsonResponse({'staff':True})

@require_POST
@csrf_protect
def sign_out(request):
    logout(request)
    return JsonResponse({'staff':False})

class ProfileViewSet(viewsets.ModelViewSet):
    queryset = models.Profile.objects.all()
    serializer_class = serializers.ProfileSerializer
    permission_classes = [PublicReadStaffWrite]

class ProjectViewSet(viewsets.ModelViewSet):
    queryset = models.Project.objects.all()
    serializer_class = serializers.ProjectSerializer
    permission_classes = [PublicReadStaffWrite]

class ExperienceViewSet(viewsets.ModelViewSet):
    queryset = models.Experience.objects.all()
    serializer_class = serializers.ExperienceSerializer
    permission_classes = [PublicReadStaffWrite]

class SkillGroupViewSet(viewsets.ModelViewSet):
    queryset = models.SkillGroup.objects.all()
    serializer_class = serializers.SkillGroupSerializer
    permission_classes = [PublicReadStaffWrite]
