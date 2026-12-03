from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name='Profile', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('name', models.CharField(max_length=255)), ('title', models.CharField(max_length=255)), ('email', models.EmailField(blank=True)), ('github', models.URLField(blank=True)), ('linkedin', models.URLField(blank=True)), ('summary', models.TextField())], options={"ordering":["id"]}),
        migrations.CreateModel(name='Project', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('title', models.CharField(max_length=255)), ('description', models.TextField()), ('tags', models.JSONField(default=list)), ('impact', models.CharField(max_length=255))], options={"ordering":["id"]}),
        migrations.CreateModel(name='Experience', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('role', models.CharField(max_length=255)), ('company', models.CharField(max_length=255, blank=True)), ('highlights', models.JSONField(default=list))], options={"ordering":["id"]}),
        migrations.CreateModel(name='SkillGroup', fields=[('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')), ('name', models.CharField(max_length=255)), ('items', models.JSONField(default=list))], options={"ordering":["id"]}),
    ]
