from django import forms
from .models import Company, Recruiter

class CompanyForm(forms.Form):
    name = forms.CharField(max_length=250, required=True, label='Name')
    contact_name = forms.CharField(max_length=250, required=False, label='Contact Name')
    glassdoor_rating = forms.DecimalField(
        max_digits=3, decimal_places=2, required=False, label='Glassdoor Rating'
    )
    description = forms.CharField(
        widget=forms.Textarea, required=False, label='Description'
    )
    logo = forms.ImageField(required=False, label='Company Logo')
    address = forms.CharField(
        max_length=250, required=False, label='Address'
    )
    phone_number = forms.CharField(
        max_length=15, required=False, label='Phone Number'
    )
    email = forms.EmailField(
        max_length=254, required=False, label='Email'
    )
    website = forms.URLField(
        max_length=250, required=False, label='Website'
    )
    industry = forms.CharField(
        max_length=100, required=False, label='Industry'
    )

class RecruiterForm(forms.Form):
    name = forms.CharField(max_length=100, required=True, label='Name')
    contact_name = forms.CharField(max_length=100, required=False, label='Contact Name')
    glassdoor_rating = forms.DecimalField(
        max_digits=3, decimal_places=2, required=False, label='Glassdoor Rating'
    )
    description = forms.CharField(
        widget=forms.Textarea, required=False, label='Description'
    )
    logo = forms.ImageField(required=False, label='Company Logo')
    address = forms.CharField(
        max_length=250, required=False, label='Address'
    )
    phone_number = forms.CharField(
        max_length=15, required=False, label='Phone Number'
    )
    email = forms.EmailField(
        max_length=254, required=False, label='Email'
    )
    website = forms.URLField(
        max_length=250, required=False, label='Website'
    )

class JobForm(forms.Form):
    date_applied = forms.DateField(required=True, label='Date Applied', 
                                  widget=forms.DateInput(attrs={'type': 'date'}))
    position = forms.CharField(max_length=250, required=True, label='Position')
    company = forms.ModelChoiceField(queryset=Company.objects.all(), required=True, label='Company')
    recruiter = forms.ModelChoiceField(queryset=Recruiter.objects.all(), required=True, label='Recruiter')
    job_description = forms.CharField(widget=forms.Textarea, required=False, label='Job Description')
    maxSalary = forms.DecimalField(max_digits=10, decimal_places=2, required=True, label='Maximum Salary')
    minSalary = forms.DecimalField(max_digits=10, decimal_places=2, required=True, label='Minimum Salary')
    status = forms.ChoiceField(
        choices=[
            ('applied', 'Applied'),
            ('interviewing', 'Interviewing'),
            ('offer_received', 'Offer Received'),
            ('rejected', 'Rejected'),
            ('accepted', 'Accepted')
        ],
        required=True,
        label='Status'
    )
    job_type = forms.ChoiceField(
        choices=[
            ('full_time', 'Full Time'),
            ('part_time', 'Part Time'),
            ('contract', 'Contract'),
        ],
        required=True,
        label='Job Type'
    )
    job_location = forms.ChoiceField(
        choices=[
            ('remote', 'Remote'),
            ('onsite', 'Onsite'),
            ('hybrid', 'Hybrid')
        ],
        required=True,
        label='Job Location'
    )
    job_url = forms.URLField(max_length=250, required=True, label='Job URL')
    follow_up_date = forms.DateField(required=False, label='Follow Up Date',
                                    widget=forms.DateInput(attrs={'type': 'date'}))
    notes = forms.CharField(widget=forms.Textarea, required=False, label='Notes')

