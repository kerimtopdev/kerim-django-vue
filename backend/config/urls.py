from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from portfolio import views
router = DefaultRouter()
router.register("profiles", views.ProfileViewSet)
router.register("projects", views.ProjectViewSet)
router.register("experience", views.ExperienceViewSet)
router.register("skills", views.SkillGroupViewSet)
urlpatterns = [path('admin/',admin.site.urls),path('api/session/',views.session),path('api/login/',views.sign_in),path('api/logout/',views.sign_out),path('api/',include(router.urls))]
