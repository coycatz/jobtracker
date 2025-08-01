import os
import django
import sys
from decimal import Decimal
from datetime import date

# Set up Django environment
sys.path.append('/home/mark/PycharmProjects/JobTracker_DjangoProject')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'JobTracker.settings')
django.setup()

# Import models
from JobTracker.models import Job, Company, Recruiter

# Get the Google company
company = Company.objects.get(name='Google')

# Get the TekSystems recruiter
recruiter = Recruiter.objects.get(name='TekSystems')

# Create a new job
job = Job(
    date_applied=date(2025, 8, 1),  # Current date from the issue description
    position="Senior Software Engineer",
    company=company,
    recruiter=recruiter,
    job_description="Develop and maintain software applications using Python and Django.",
    maxSalary=Decimal("150000.00"),
    minSalary=Decimal("120000.00"),
    status="applied",
    job_type="full_time",
    job_location="remote",
    job_url="https://careers.google.com/jobs/senior-software-engineer",
    follow_up_date=date(2025, 8, 15),
    notes="Applied through the company website. Waiting for initial screening call."
)

# Save the job to the database
job.save()

print(f"Created job: {job.position} at {job.company.name}")
print(f"Job ID: {job.id}")
print(f"Date Applied: {job.date_applied}")
print(f"Salary Range: ${job.minSalary} - ${job.maxSalary}")
print(f"Status: {job.status}")
print(f"Job Type: {job.job_type}")
print(f"Location: {job.job_location}")