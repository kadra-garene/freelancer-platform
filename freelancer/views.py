from django.urls import reverse
from django.shortcuts import get_object_or_404
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import FreelancerProfileForm
from django.db.models import Q
from job.models import Job, Proposal

def freelancer_dashboard(request):
    jobs = Job.objects.all()  # fetch all jobs
    return render(request, 'freelancer/freelancer_dashboard.html', {'jobs': jobs})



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
def profile(request):
    return render(request,'freelancer/create_profile.html')


@login_required
def edit_profile(request):
    freelancer = freelancer.objects.get(user=request.user)
    if request.method == "POST":
        form = FreelancerProfileForm(request.POST, request.FILES, instance=freelancer)
        if form.is_valid():
            form.save()
            return redirect('freelancer_dashboard')  # Change to your dashboard name
    else:
        form = FreelancerProfileForm(instance=freelancer)

    return render(request, 'freelancer/edit_profile.html', {'form': form})

@login_required
def apply_jobs(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    return render(request, 'job/apply_jobs.html', {'job': job})

@login_required
def my_applications(request):
    # Get all proposals for the logged-in user
    proposals = Proposal.objects.filter(freelancer=request.user).select_related('job')

    return render(request, 'job/my_applications.html', {'proposals': proposals})
@login_required
def search_jobs(request):
    query = request.GET.get("q", "")  # get ?q= value
    jobs = Job.objects.all()  # default empty

    if query:
        jobs = Job.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(category__icontains=query) |
            Q(skills_required__icontains=query)
        )

    return render(request, "freelancer/search_results.html", {
        "jobs": jobs,
        "query": query,
    })