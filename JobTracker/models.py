from django.db import models

class Job(models.Model):
    date_applied = models.DateField()
    position = models.CharField(max_length=250)
    company = models.ForeignKey(
        'Company',
        on_delete=models.CASCADE,
        related_name='job'
    )
    recruiter = models.ForeignKey(
        'Recruiter',
        on_delete=models.CASCADE,
        related_name='job'
    )
    job_description = models.TextField(blank=True, null=True)
    maxSalary = models.DecimalField(max_digits=10, decimal_places=2)
    minSalary = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(
        max_length=50,
        choices=[
            ('applied', 'Applied'),
            ('interviewing', 'Interviewing'),
            ('offer_received', 'Offer Received'),
            ('rejected', 'Rejected'),
            ('accepted', 'Accepted')
        ],
        default='applied'
    )
    job_type = models.CharField(
        max_length=10,
        choices=[
                ('full_time', 'Full Time'),
                ('part_time', 'Part Time'),
                ('contract', 'Contract'),
            ],
    )
    job_location  = models.CharField(
        max_length=250,
        choices=[
                ('remote', 'Remote'),
                ('onsite', 'Onsite'),
                ('hybrid', 'Hybrid')
            ],
    )
    job_url = models.URLField(max_length=250)
    follow_up_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.date_applied}{self.position} at {self.company}"

class Company(models.Model):
    name = models.CharField(max_length=250)
    contact_name = models.CharField(max_length=250, blank=True, null=True)
    glassdoor_rating = models.DecimalField(max_digits=3, decimal_places=2, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    logo = models.ImageField(upload_to='company_logos/', blank=True, null=True)
    address = models.CharField(max_length=250, blank=True, null=True)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    email = models.EmailField(max_length=254, blank=True, null=True)
    website = models.URLField(max_length=250, blank=True, null=True)
    industry = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Recruiter(models.Model):
    name = models.CharField(max_length=250)
    contact_name = models.CharField(max_length=250, blank=True, null=True)
    glassdoor_rating = models.DecimalField(max_digits=3, decimal_places=2, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    logo = models.ImageField(upload_to='company_logos/', blank=True, null=True)
    address = models.CharField(max_length=250, blank=True, null=True)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    email = models.EmailField(max_length=254, blank=True, null=True)
    website = models.URLField(max_length=250, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name