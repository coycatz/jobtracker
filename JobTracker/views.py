from django.shortcuts import render, redirect, get_object_or_404
from .forms import RecruiterForm, JobForm, CompanyForm
from .models import Recruiter, Job, Company


def recruiter_view(request):
    recruiters = Recruiter.objects.all()
    recruiter_id = request.GET.get('id')
    
    # If an ID is provided, we're updating an existing recruiter
    if recruiter_id:
        recruiter = get_object_or_404(Recruiter, id=recruiter_id)
        if request.method == 'POST':
            form = RecruiterForm(request.POST, request.FILES)
            if form.is_valid():
                # Update the existing recruiter with form data
                recruiter.name = form.cleaned_data['name']
                recruiter.contact_name = form.cleaned_data['contact_name']
                recruiter.glassdoor_rating = form.cleaned_data['glassdoor_rating']
                recruiter.description = form.cleaned_data['description']
                if form.cleaned_data['logo']:
                    recruiter.logo = form.cleaned_data['logo']
                recruiter.address = form.cleaned_data['address']
                recruiter.phone_number = form.cleaned_data['phone_number']
                recruiter.email = form.cleaned_data['email']
                recruiter.website = form.cleaned_data['website']
                recruiter.save()
                return redirect('recruiter_view')
        else:
            # Pre-populate the form with existing recruiter data
            form = RecruiterForm(initial={
                'name': recruiter.name,
                'contact_name': recruiter.contact_name,
                'glassdoor_rating': recruiter.glassdoor_rating,
                'description': recruiter.description,
                'address': recruiter.address,
                'phone_number': recruiter.phone_number,
                'email': recruiter.email,
                'website': recruiter.website,
            })
    # Otherwise, we're creating a new recruiter
    else:
        if request.method == 'POST':
            form = RecruiterForm(request.POST, request.FILES)
            if form.is_valid():
                # Create a new recruiter with form data
                new_recruiter = Recruiter(
                    name=form.cleaned_data['name'],
                    contact_name=form.cleaned_data['contact_name'],
                    glassdoor_rating=form.cleaned_data['glassdoor_rating'],
                    description=form.cleaned_data['description'],
                    logo=form.cleaned_data.get('logo'),
                    address=form.cleaned_data['address'],
                    phone_number=form.cleaned_data['phone_number'],
                    email=form.cleaned_data['email'],
                    website=form.cleaned_data['website'],
                )
                new_recruiter.save()
                return redirect('recruiter_view')
        else:
            form = RecruiterForm()
    
    return render(request, 'recruiter.html', {
        'recruiters': recruiters,
        'form': form,
        'editing_id': recruiter_id
    })


def jobs_view(request):
    jobs = Job.objects.all()
    job_id = request.GET.get('id')
    
    # If an ID is provided, we're updating an existing job
    if job_id:
        job = get_object_or_404(Job, id=job_id)
        if request.method == 'POST':
            form = JobForm(request.POST)
            if form.is_valid():
                # Update the existing job with form data
                job.date_applied = form.cleaned_data['date_applied']
                job.position = form.cleaned_data['position']
                job.company = form.cleaned_data['company']
                job.recruiter = form.cleaned_data['recruiter']
                job.job_description = form.cleaned_data['job_description']
                job.maxSalary = form.cleaned_data['maxSalary']
                job.minSalary = form.cleaned_data['minSalary']
                job.status = form.cleaned_data['status']
                job.job_type = form.cleaned_data['job_type']
                job.job_location = form.cleaned_data['job_location']
                job.job_url = form.cleaned_data['job_url']
                job.follow_up_date = form.cleaned_data['follow_up_date']
                job.notes = form.cleaned_data['notes']
                job.save()
                return redirect('jobs_view')
        else:
            # Pre-populate the form with existing job data
            form = JobForm(initial={
                'date_applied': job.date_applied,
                'position': job.position,
                'company': job.company,
                'recruiter': job.recruiter,
                'job_description': job.job_description,
                'maxSalary': job.maxSalary,
                'minSalary': job.minSalary,
                'status': job.status,
                'job_type': job.job_type,
                'job_location': job.job_location,
                'job_url': job.job_url,
                'follow_up_date': job.follow_up_date,
                'notes': job.notes,
            })
    # Otherwise, we're creating a new job
    else:
        if request.method == 'POST':
            form = JobForm(request.POST)
            if form.is_valid():
                # Create a new job with form data
                new_job = Job(
                    date_applied=form.cleaned_data['date_applied'],
                    position=form.cleaned_data['position'],
                    company=form.cleaned_data['company'],
                    recruiter=form.cleaned_data['recruiter'],
                    job_description=form.cleaned_data['job_description'],
                    maxSalary=form.cleaned_data['maxSalary'],
                    minSalary=form.cleaned_data['minSalary'],
                    status=form.cleaned_data['status'],
                    job_type=form.cleaned_data['job_type'],
                    job_location=form.cleaned_data['job_location'],
                    job_url=form.cleaned_data['job_url'],
                    follow_up_date=form.cleaned_data['follow_up_date'],
                    notes=form.cleaned_data['notes'],
                )
                new_job.save()
                return redirect('jobs_view')
        else:
            form = JobForm()
    
    return render(request, 'jobs.html', {
        'jobs': jobs,
        'form': form,
        'editing_id': job_id
    })


def company_view(request):
    companies = Company.objects.all()
    company_id = request.GET.get('id')
    
    # If an ID is provided, we're updating an existing company
    if company_id:
        company = get_object_or_404(Company, id=company_id)
        if request.method == 'POST':
            form = CompanyForm(request.POST, request.FILES)
            if form.is_valid():
                # Update the existing company with form data
                company.name = form.cleaned_data['name']
                company.contact_name = form.cleaned_data['contact_name']
                company.glassdoor_rating = form.cleaned_data['glassdoor_rating']
                company.description = form.cleaned_data['description']
                if form.cleaned_data['logo']:
                    company.logo = form.cleaned_data['logo']
                company.address = form.cleaned_data['address']
                company.phone_number = form.cleaned_data['phone_number']
                company.email = form.cleaned_data['email']
                company.website = form.cleaned_data['website']
                company.industry = form.cleaned_data['industry']
                company.save()
                return redirect('company_view')
        else:
            # Pre-populate the form with existing company data
            form = CompanyForm(initial={
                'name': company.name,
                'contact_name': company.contact_name,
                'glassdoor_rating': company.glassdoor_rating,
                'description': company.description,
                'address': company.address,
                'phone_number': company.phone_number,
                'email': company.email,
                'website': company.website,
                'industry': company.industry,
            })
    # Otherwise, we're creating a new company
    else:
        if request.method == 'POST':
            form = CompanyForm(request.POST, request.FILES)
            if form.is_valid():
                # Create a new company with form data
                new_company = Company(
                    name=form.cleaned_data['name'],
                    contact_name=form.cleaned_data['contact_name'],
                    glassdoor_rating=form.cleaned_data['glassdoor_rating'],
                    description=form.cleaned_data['description'],
                    logo=form.cleaned_data.get('logo'),
                    address=form.cleaned_data['address'],
                    phone_number=form.cleaned_data['phone_number'],
                    email=form.cleaned_data['email'],
                    website=form.cleaned_data['website'],
                    industry=form.cleaned_data['industry'],
                )
                new_company.save()
                return redirect('company_view')
        else:
            form = CompanyForm()
    
    return render(request, 'company.html', {
        'companies': companies,
        'form': form,
        'editing_id': company_id
    })