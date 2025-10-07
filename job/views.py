from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from job.models import Job
from .forms import ProjectForm
from .forms import ProposalForm
from .models import Job, Proposal

# List all available jobs
def jobs_list(request):
    jobs = Job.objects.all()
    return render(request, 'job/jobs_list.html', {'jobs': jobs})

# Job detail page
def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    return render(request, 'job/job_detail.html', {'job': job})

# Post a new project
@login_required
def post_project(request):
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.client = request.user
            project.save()
            messages.success(request, "Project posted successfully.")
            return redirect('job:my_projects')
    else:
        form = ProjectForm()
    return render(request, 'job/post_project.html', {'form': form})

# My projects (projects posted by the logged-in client)
@login_required
def my_projects(request):
    projects = Job.objects.filter(client=request.user)
    return render(request, 'job/my_projects.html', {'projects': projects})

# Edit project
@login_required
def edit_project(request, project_id):
    project = get_object_or_404(Job, id=project_id, client=request.user)
    
    if request.method == "POST":
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, "Project updated successfully.")
            return redirect('job:my_projects')
    else:
        form = ProjectForm(instance=project)
    
    return render(request, 'job/edit_project.html', {'form': form, 'project': project})

# Delete project
@login_required
def delete_project(request, project_id):
    project = get_object_or_404(Job, id=project_id, client=request.user)
    
    if request.method == "POST":
        project.delete()
        messages.success(request, "Project deleted successfully.")
        return redirect('job:my_projects')
    
    return render(request, 'job/delete_project.html', {'project': project})
def jobs_list(request):
    # For now, just pass a dummy list of jobs to the template
   jobs = Job.objects.all() 
   return render(request, 'job/jobs_list.html', {'jobs': jobs})

def job_detail(request, job_id):
    job = next((job for job in job if job['id'] == job_id), None)
    if not job:
        # or use: job = get_object_or_404(JobModel, pk=job_id) if you have a model
        return render(request, 'freelancer/job_not_found.html')
    return render(request, 'freelancer/job_detail.html', {'job': job})
@login_required
def browse_jobs(request):
    jobs = Job.objects.all()  # Fetch all posted jobs
    return render(request, 'job/browse_jobs.html', {'jobs': jobs})
@login_required
def apply_jobs(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    if request.method == "POST":
        form = ProposalForm(request.POST)
        if form.is_valid():
            proposal = form.save(commit=False)
            proposal.job = job
            proposal.freelancer = request.user
            proposal.save()
            return redirect("freelancer:my_applications")  # redirect after saving
    else:
        form = ProposalForm()

    return render(request, "job/apply_jobs.html", {"job": job, "form": form})


@login_required
def my_applications(request):
    proposals = Proposal.objects.filter(freelancer=request.user)
    return render(request, 'job/my_applications.html', {'applications':my_applications})

