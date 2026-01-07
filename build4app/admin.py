
# Register your models here.
from django.contrib import admin
from .models import Project, IdeaFormSubmission

admin.site.register(Project)
admin.site.register(IdeaFormSubmission)
