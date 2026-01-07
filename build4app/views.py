from django.shortcuts import render, redirect
from .models import Project, IdeaFormSubmission
from django.contrib import messages

def index(request):
    projects = Project.objects.all()

    if request.method == 'POST':
        # Get form data manually
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone', '')
        project_type = request.POST.get('project_type')
        description = request.POST.get('description')
        agree_updates = request.POST.get('agree_updates') == 'on'  # Checkbox

        # Simple validation
        if not all([name, email, project_type, description]):
            messages.error(request, "Please fill in all required fields.")
            return redirect('index')

        # Save to DB
        IdeaFormSubmission.objects.create(
            name=name,
            email=email,
            phone=phone,
            project_type=project_type,
            description=description,
            agree_updates=agree_updates
        )

        messages.success(request, "Your idea has been submitted successfully!")
        return redirect('index')

    return render(request, 'index.html', {
        'projects': projects
    })
