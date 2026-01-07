from django.db import models
from django.core.validators import FileExtensionValidator

class Project(models.Model):
    title = models.CharField(max_length=200)
    short_description = models.TextField()
    image = models.ImageField(upload_to='projects/', validators=[FileExtensionValidator(['jpg', 'jpeg', 'png', 'webp'])], blank=True, null=True)
    gradient_start = models.CharField(max_length=20, default="#000")
    gradient_end = models.CharField(max_length=20, default="#fff")
    case_study_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title


class IdeaFormSubmission(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    project_type = models.CharField(max_length=50)
    description = models.TextField()
    agree_updates = models.BooleanField(default=False)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.project_type}"
