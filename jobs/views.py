from django.shortcuts import render, redirect, get_object_or_404
from .models import Job

def job_list(request):
    jobs = Job.objects.all()
    return render(request, 'jobs/job_list.html', {'jobs': jobs})

def job_add(request):
    if request.method == 'POST':
        Job.objects.create(
            company=request.POST['company'],
            role=request.POST['role'],
            status=request.POST['status'],
            applied_date=request.POST['applied_date'] or None,
            url=request.POST['url'],
            notes=request.POST['notes'],
        )
        return redirect('job_list')
    return render(request, 'jobs/job_add.html')

def job_update(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if request.method == 'POST':
        job.status = request.POST['status']
        job.notes = request.POST['notes']
        job.save()
        return redirect('job_list')
    return render(request, 'jobs/job_update.html', {'job': job})

def job_delete(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if request.method == 'POST':
        job.delete()
        return redirect('job_list')
    return render(request, 'jobs/job_confirm_delete.html', {'job': job})
