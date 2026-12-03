from rest_framework import serializers
from . import models

class ProfileSerializer(serializers.ModelSerializer):
    def validate_github(self, value):
        return self.validate_web_url(value)
    def validate_linkedin(self, value):
        return self.validate_web_url(value)
    def validate_web_url(self, value):
        if value and not value.lower().startswith(("https://", "http://")):
            raise serializers.ValidationError("Use an HTTP or HTTPS URL.")
        return value
    class Meta:
        model = models.Profile
        fields = "__all__"

class ProjectSerializer(serializers.ModelSerializer):
    tags = serializers.ListField(child=serializers.CharField(max_length=2000), allow_empty=True)
    class Meta:
        model = models.Project
        fields = "__all__"

class ExperienceSerializer(serializers.ModelSerializer):
    highlights = serializers.ListField(child=serializers.CharField(max_length=2000), allow_empty=True)
    class Meta:
        model = models.Experience
        fields = "__all__"

class SkillGroupSerializer(serializers.ModelSerializer):
    items = serializers.ListField(child=serializers.CharField(max_length=2000), allow_empty=True)
    class Meta:
        model = models.SkillGroup
        fields = "__all__"
