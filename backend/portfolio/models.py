from django.db import models

class Profile(models.Model):
    name = models.CharField(max_length=255)
    title = models.CharField(max_length=255)
    email = models.EmailField(blank=True)
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    summary = models.TextField()
    class Meta:
        ordering = ["id"]
    def __str__(self):
        return self.name

class Project(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    tags = models.JSONField(default=list)
    impact = models.CharField(max_length=255)
    class Meta:
        ordering = ["id"]
    def __str__(self):
        return self.title

class Experience(models.Model):
    role = models.CharField(max_length=255)
    company = models.CharField(max_length=255, blank=True)
    highlights = models.JSONField(default=list)
    class Meta:
        ordering = ["id"]
    def __str__(self):
        return self.role

class SkillGroup(models.Model):
    name = models.CharField(max_length=255)
    items = models.JSONField(default=list)
    class Meta:
        ordering = ["id"]
    def __str__(self):
        return self.name
