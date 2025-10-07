from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from job.models import Job
from job.models import Proposal
from django.shortcuts import  get_object_or_404
def client_dashboard(request):
    projects = []  # default empty list
    
    if request.user.is_authenticated:
        projects = Job.objects.filter(client=request.user)
    
    return render(request, 'client/client_dashboard.html', {'projects': projects})
def messages(request):
    inbox = messages.objects.filter(receiver=request.user)
    sent = messages.objects.filter(sender=request.user)
    return render(request, "client/messages.html", {"inbox": inbox, "sent": sent})
@login_required
def payments(request):
    payments = payments.objects.filter(freelancer=request.user)
    return render(request, "client/payments.html", {"payments": payments})
@login_required
def client_proposals(request):
    # Show only jobs posted by the logged-in client
    jobs = Job.objects.filter(client=request.user).prefetch_related('proposals')

    if request.method == "POST":
        proposal_id = request.POST.get("proposal_id")
        action = request.POST.get("action")
        proposal = get_object_or_404(Proposal, id=proposal_id, job__client=request.user)

        if action == "accept":
            proposal.status = "accepted"
        elif action == "reject":
            proposal.status = "rejected"
        proposal.save()

    return render(request, "client/client_proposals.html", {"jobs": jobs})