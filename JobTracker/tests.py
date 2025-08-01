from django.test import TestCase, Client
from django.urls import reverse
from .models import Recruiter, Company, Job
from .forms import RecruiterForm, CompanyForm
import tempfile
from PIL import Image
import io
from decimal import Decimal
from datetime import date

class RecruiterViewTests(TestCase):
    def setUp(self):
        # Create a test client
        self.client = Client()
        
        # Create a test recruiter
        self.recruiter = Recruiter.objects.create(
            name="Test Recruiter",
            contact_name="Test Contact",
            glassdoor_rating=4.5,
            description="Test Description",
            address="123 Test St",
            phone_number="123-456-7890",
            email="test@example.com",
            website="https://example.com"
        )
        
        # URL for the recruiter view
        self.url = reverse('recruiter_view')
        
    def create_test_image(self):
        # Create a test image file
        image = Image.new('RGB', (100, 100), color='red')
        image_file = io.BytesIO()
        image.save(image_file, 'png')
        image_file.name = 'test.png'
        image_file.seek(0)
        return image_file
        
    def test_get_request_no_id(self):
        """Test GET request without an ID (should display all recruiters and a form)"""
        response = self.client.get(self.url)
        
        # Check that the response is 200 OK
        self.assertEqual(response.status_code, 200)
        
        # Check that the recruiters are in the context
        self.assertIn('recruiters', response.context)
        
        # Check that all recruiters are in the context
        db_recruiters = list(Recruiter.objects.all())
        context_recruiters = list(response.context['recruiters'])
        self.assertEqual(len(db_recruiters), len(context_recruiters))
        for recruiter in db_recruiters:
            self.assertIn(recruiter, context_recruiters)
        
        # Check that the form is in the context
        self.assertIn('form', response.context)
        self.assertIsInstance(response.context['form'], RecruiterForm)
        
        # Check that editing_id is None
        self.assertIn('editing_id', response.context)
        self.assertIsNone(response.context['editing_id'])
        
    def test_get_request_with_id(self):
        """Test GET request with a valid ID (should display a form pre-populated with recruiter data)"""
        response = self.client.get(f"{self.url}?id={self.recruiter.id}")
        
        # Check that the response is 200 OK
        self.assertEqual(response.status_code, 200)
        
        # Check that the form is pre-populated with recruiter data
        form = response.context['form']
        self.assertEqual(form.initial['name'], self.recruiter.name)
        self.assertEqual(form.initial['contact_name'], self.recruiter.contact_name)
        self.assertEqual(form.initial['glassdoor_rating'], self.recruiter.glassdoor_rating)
        self.assertEqual(form.initial['description'], self.recruiter.description)
        self.assertEqual(form.initial['address'], self.recruiter.address)
        self.assertEqual(form.initial['phone_number'], self.recruiter.phone_number)
        self.assertEqual(form.initial['email'], self.recruiter.email)
        self.assertEqual(form.initial['website'], self.recruiter.website)
        
        # Check that editing_id is set correctly
        self.assertEqual(response.context['editing_id'], str(self.recruiter.id))
        
    def test_post_request_create_recruiter(self):
        """Test POST request to create a new recruiter"""
        # Create form data
        form_data = {
            'name': 'New Recruiter',
            'contact_name': 'New Contact',
            'glassdoor_rating': 4.2,
            'description': 'New Description',
            'address': '456 New St',
            'phone_number': '987-654-3210',
            'email': 'new@example.com',
            'website': 'https://new-example.com'
        }
        
        # Submit the form
        response = self.client.post(self.url, form_data)
        
        # Check that the response redirects to the recruiter view
        self.assertRedirects(response, self.url)
        
        # Check that a new recruiter was created
        self.assertEqual(Recruiter.objects.count(), 2)
        
        # Check that the new recruiter has the correct data
        new_recruiter = Recruiter.objects.get(name='New Recruiter')
        self.assertEqual(new_recruiter.contact_name, 'New Contact')
        self.assertEqual(new_recruiter.glassdoor_rating, Decimal('4.20'))
        self.assertEqual(new_recruiter.description, 'New Description')
        self.assertEqual(new_recruiter.address, '456 New St')
        self.assertEqual(new_recruiter.phone_number, '987-654-3210')
        self.assertEqual(new_recruiter.email, 'new@example.com')
        self.assertEqual(new_recruiter.website, 'https://new-example.com')
        
    def test_post_request_update_recruiter(self):
        """Test POST request to update an existing recruiter"""
        # Create form data
        form_data = {
            'name': 'Updated Recruiter',
            'contact_name': 'Updated Contact',
            'glassdoor_rating': 3.8,
            'description': 'Updated Description',
            'address': '789 Updated St',
            'phone_number': '555-555-5555',
            'email': 'updated@example.com',
            'website': 'https://updated-example.com'
        }
        
        # Submit the form with the recruiter ID in the URL
        response = self.client.post(f"{self.url}?id={self.recruiter.id}", form_data)
        
        # Check that the response redirects to the recruiter view
        self.assertRedirects(response, self.url)
        
        # Refresh the recruiter from the database
        self.recruiter.refresh_from_db()
        
        # Check that the recruiter was updated with the correct data
        self.assertEqual(self.recruiter.name, 'Updated Recruiter')
        self.assertEqual(self.recruiter.contact_name, 'Updated Contact')
        self.assertEqual(self.recruiter.glassdoor_rating, Decimal('3.80'))
        self.assertEqual(self.recruiter.description, 'Updated Description')
        self.assertEqual(self.recruiter.address, '789 Updated St')
        self.assertEqual(self.recruiter.phone_number, '555-555-5555')
        self.assertEqual(self.recruiter.email, 'updated@example.com')
        self.assertEqual(self.recruiter.website, 'https://updated-example.com')
        
    def test_post_request_with_invalid_data(self):
        """Test POST request with invalid data (missing required field)"""
        # Create form data with missing required field (name)
        form_data = {
            'contact_name': 'Invalid Contact',
            'glassdoor_rating': 2.5,
            'description': 'Invalid Description',
            'address': '999 Invalid St',
            'phone_number': '111-222-3333',
            'email': 'invalid@example.com',
            'website': 'https://invalid-example.com'
        }
        
        # Submit the form
        response = self.client.post(self.url, form_data)
        
        # Check that the response is 200 OK (form is redisplayed)
        self.assertEqual(response.status_code, 200)
        
        # Check that the form has errors
        self.assertTrue(response.context['form'].errors)
        
        # Check that no new recruiter was created
        self.assertEqual(Recruiter.objects.count(), 1)
        
    def test_post_request_with_image(self):
        """Test POST request with an image file"""
        # Create form data with an image
        form_data = {
            'name': 'Image Recruiter',
            'contact_name': 'Image Contact',
            'glassdoor_rating': 4.0,
            'description': 'Image Description',
            'address': '123 Image St',
            'phone_number': '444-444-4444',
            'email': 'image@example.com',
            'website': 'https://image-example.com'
        }
        
        # Add the image file
        image_file = self.create_test_image()
        form_data['logo'] = image_file
        
        # Submit the form
        response = self.client.post(self.url, form_data)
        
        # Check that the response redirects to the recruiter view
        self.assertRedirects(response, self.url)
        
        # Check that a new recruiter was created
        self.assertEqual(Recruiter.objects.count(), 2)
        
        # Check that the new recruiter has an image
        new_recruiter = Recruiter.objects.get(name='Image Recruiter')
        self.assertTrue(new_recruiter.logo)
        
    def test_get_request_with_nonexistent_id(self):
        """Test GET request with a non-existent ID (should return 404)"""
        response = self.client.get(f"{self.url}?id=999")
        
        # Check that the response is 404 Not Found
        self.assertEqual(response.status_code, 404)


class CompanyViewTests(TestCase):
    def setUp(self):
        # Create a test client
        self.client = Client()
        
        # Create a test company
        self.company = Company.objects.create(
            name="Test Company",
            contact_name="Company Contact",
            glassdoor_rating=4.2,
            description="Company Description",
            address="456 Company St",
            phone_number="555-123-4567",
            email="company@example.com",
            website="https://company-example.com",
            industry="Technology"
        )
        
        # URL for the company view
        self.url = reverse('company_view')
        
    def create_test_image(self):
        # Create a test image file
        image = Image.new('RGB', (100, 100), color='red')
        image_file = io.BytesIO()
        image.save(image_file, 'png')
        image_file.name = 'test.png'
        image_file.seek(0)
        return image_file
        
    def test_get_request_no_id(self):
        """Test GET request without an ID (should display all companies and a form)"""
        response = self.client.get(self.url)
        
        # Check that the response is 200 OK
        self.assertEqual(response.status_code, 200)
        
        # Check that the companies are in the context
        self.assertIn('companies', response.context)
        
        # Check that all companies are in the context
        db_companies = list(Company.objects.all())
        context_companies = list(response.context['companies'])
        self.assertEqual(len(db_companies), len(context_companies))
        for company in db_companies:
            self.assertIn(company, context_companies)
        
        # Check that the form is in the context
        self.assertIn('form', response.context)
        self.assertIsInstance(response.context['form'], CompanyForm)
        
        # Check that editing_id is None
        self.assertIn('editing_id', response.context)
        self.assertIsNone(response.context['editing_id'])
        
    def test_get_request_with_id(self):
        """Test GET request with a valid ID (should display a form pre-populated with company data)"""
        response = self.client.get(f"{self.url}?id={self.company.id}")
        
        # Check that the response is 200 OK
        self.assertEqual(response.status_code, 200)
        
        # Check that the form is pre-populated with company data
        form = response.context['form']
        self.assertEqual(form.initial['name'], self.company.name)
        self.assertEqual(form.initial['contact_name'], self.company.contact_name)
        # Compare the float values with a small delta to account for floating point precision
        self.assertAlmostEqual(float(form.initial['glassdoor_rating']), float(self.company.glassdoor_rating), places=2)
        self.assertEqual(form.initial['description'], self.company.description)
        self.assertEqual(form.initial['address'], self.company.address)
        self.assertEqual(form.initial['phone_number'], self.company.phone_number)
        self.assertEqual(form.initial['email'], self.company.email)
        self.assertEqual(form.initial['website'], self.company.website)
        self.assertEqual(form.initial['industry'], self.company.industry)
        
        # Check that editing_id is set correctly
        self.assertEqual(response.context['editing_id'], str(self.company.id))
        
    def test_post_request_create_company(self):
        """Test POST request to create a new company"""
        # Create form data
        form_data = {
            'name': 'New Company',
            'contact_name': 'New Contact',
            'glassdoor_rating': 4.7,
            'description': 'New Description',
            'address': '123 New St',
            'phone_number': '555-123-7890',
            'email': 'new@example.com',
            'website': 'https://new-example.com',
            'industry': 'Software'
        }
        
        # Submit the form
        response = self.client.post(self.url, form_data)
        
        # Check that the response redirects to the company view
        self.assertRedirects(response, self.url)
        
        # Check that a new company was created
        self.assertEqual(Company.objects.count(), 2)
        
        # Check that the new company has the correct data
        new_company = Company.objects.get(name='New Company')
        self.assertEqual(new_company.contact_name, 'New Contact')
        self.assertEqual(new_company.glassdoor_rating, Decimal('4.70'))
        self.assertEqual(new_company.description, 'New Description')
        self.assertEqual(new_company.address, '123 New St')
        self.assertEqual(new_company.phone_number, '555-123-7890')
        self.assertEqual(new_company.email, 'new@example.com')
        self.assertEqual(new_company.website, 'https://new-example.com')
        self.assertEqual(new_company.industry, 'Software')
        
    def test_post_request_update_company(self):
        """Test POST request to update an existing company"""
        # Create form data
        form_data = {
            'name': 'Updated Company',
            'contact_name': 'Updated Contact',
            'glassdoor_rating': 3.9,
            'description': 'Updated Description',
            'address': '789 Updated St',
            'phone_number': '555-987-6543',
            'email': 'updated@example.com',
            'website': 'https://updated-example.com',
            'industry': 'Technology Consulting'
        }
        
        # Submit the form with the company ID in the URL
        response = self.client.post(f"{self.url}?id={self.company.id}", form_data)
        
        # Check that the response redirects to the company view
        self.assertRedirects(response, self.url)
        
        # Refresh the company from the database
        self.company.refresh_from_db()
        
        # Check that the company was updated with the correct data
        self.assertEqual(self.company.name, 'Updated Company')
        self.assertEqual(self.company.contact_name, 'Updated Contact')
        self.assertEqual(self.company.glassdoor_rating, Decimal('3.90'))
        self.assertEqual(self.company.description, 'Updated Description')
        self.assertEqual(self.company.address, '789 Updated St')
        self.assertEqual(self.company.phone_number, '555-987-6543')
        self.assertEqual(self.company.email, 'updated@example.com')
        self.assertEqual(self.company.website, 'https://updated-example.com')
        self.assertEqual(self.company.industry, 'Technology Consulting')
        
    def test_post_request_with_invalid_data(self):
        """Test POST request with invalid data (missing required field)"""
        # Create form data with missing required field (name)
        form_data = {
            'contact_name': 'Invalid Contact',
            'glassdoor_rating': 2.5,
            'description': 'Invalid Description',
            'address': '999 Invalid St',
            'phone_number': '111-222-3333',
            'email': 'invalid@example.com',
            'website': 'https://invalid-example.com',
            'industry': 'Invalid Industry'
        }
        
        # Submit the form
        response = self.client.post(self.url, form_data)
        
        # Check that the response is 200 OK (form is redisplayed)
        self.assertEqual(response.status_code, 200)
        
        # Check that the form has errors
        self.assertTrue(response.context['form'].errors)
        
        # Check that no new company was created
        self.assertEqual(Company.objects.count(), 1)
        
    def test_post_request_with_image(self):
        """Test POST request with an image file"""
        # Create form data with an image
        form_data = {
            'name': 'Image Company',
            'contact_name': 'Image Contact',
            'glassdoor_rating': 4.0,
            'description': 'Image Description',
            'address': '123 Image St',
            'phone_number': '444-444-4444',
            'email': 'image@example.com',
            'website': 'https://image-example.com',
            'industry': 'Image Industry'
        }
        
        # Add the image file
        image_file = self.create_test_image()
        form_data['logo'] = image_file
        
        # Submit the form
        response = self.client.post(self.url, form_data)
        
        # Check that the response redirects to the company view
        self.assertRedirects(response, self.url)
        
        # Check that a new company was created
        self.assertEqual(Company.objects.count(), 2)
        
        # Check that the new company has an image
        new_company = Company.objects.get(name='Image Company')
        self.assertTrue(new_company.logo)
        
    def test_get_request_with_nonexistent_id(self):
        """Test GET request with a non-existent ID (should return 404)"""
        response = self.client.get(f"{self.url}?id=999")
        
        # Check that the response is 404 Not Found
        self.assertEqual(response.status_code, 404)


class JobsViewTests(TestCase):
    def setUp(self):
        # Create a test client
        self.client = Client()
        
        # Create a test company
        self.company = Company.objects.create(
            name="Test Company",
            contact_name="Company Contact",
            glassdoor_rating=4.2,
            description="Company Description",
            address="456 Company St",
            phone_number="555-123-4567",
            email="company@example.com",
            website="https://company-example.com",
            industry="Technology"
        )
        
        # Create a test recruiter
        self.recruiter = Recruiter.objects.create(
            name="Test Recruiter",
            contact_name="Recruiter Contact",
            glassdoor_rating=4.0,
            description="Recruiter Description",
            address="789 Recruiter St",
            phone_number="555-987-6543",
            email="recruiter@example.com",
            website="https://recruiter-example.com"
        )
        
        # Create a test job
        self.job = Job.objects.create(
            date_applied=date(2025, 7, 15),
            position="Software Engineer",
            company=self.company,
            recruiter=self.recruiter,
            job_description="Test job description",
            maxSalary=Decimal("120000.00"),
            minSalary=Decimal("100000.00"),
            status="applied",
            job_type="full_time",
            job_location="remote",
            job_url="https://job-example.com",
            follow_up_date=date(2025, 7, 30),
            notes="Test notes"
        )
        
        # URL for the jobs view
        self.url = reverse('jobs_view')
        
    def test_get_request(self):
        """Test GET request to jobs_view (should display all jobs)"""
        response = self.client.get(self.url)
        
        # Check that the response is 200 OK
        self.assertEqual(response.status_code, 200)
        
        # Check that the jobs are in the context
        self.assertIn('jobs', response.context)
        
        # Check that all jobs are in the context
        db_jobs = list(Job.objects.all())
        context_jobs = list(response.context['jobs'])
        self.assertEqual(len(db_jobs), len(context_jobs))
        for job in db_jobs:
            self.assertIn(job, context_jobs)
            
        # Check that our test job is in the context
        self.assertIn(self.job, context_jobs)
        
        # Check that the job has the correct data
        job = context_jobs[0]  # Since we only have one job
        self.assertEqual(job.position, "Software Engineer")
        self.assertEqual(job.company, self.company)
        self.assertEqual(job.recruiter, self.recruiter)
        self.assertEqual(job.maxSalary, Decimal("120000.00"))
        self.assertEqual(job.minSalary, Decimal("100000.00"))
        self.assertEqual(job.status, "applied")
        self.assertEqual(job.job_type, "full_time")
        self.assertEqual(job.job_location, "remote")
