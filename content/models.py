from django.db import models

# Create your models here.
class Service(models.Model):
    position= models.BigIntegerField()
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='services/')
    link = models.URLField()
    icon_class = models.CharField(max_length=100)

    def __str__(self):
        return self.title
    
class TeamMember(models.Model):
    no = models.IntegerField()
    name = models.CharField(max_length=200)
    position = models.CharField(max_length=200)
    image = models.ImageField(upload_to='team/')
    facebook_link = models.URLField(blank=True, null=True)
    twitter_link = models.URLField(blank=True, null=True)
    google_plus_link = models.URLField(blank=True, null=True)
    linkedin_link = models.URLField(blank=True, null=True)
    details_link = models.URLField(null=True)
    biography = models.TextField(blank=True, null=True)  # New field for biography
    skills = models.JSONField(blank=True, null=True)  # New field for skills as JSON

    def __str__(self):
        return self.name
    
class PortfolioItem(models.Model):
    position = models.IntegerField()
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='portfolio/')
    link = models.URLField()
    categories = models.ManyToManyField('Category', related_name='portfolio_items')
    project_type = models.CharField(max_length=200, blank=True, null=True)
    clients = models.CharField(max_length=200, blank=True, null=True)
    architects = models.CharField(max_length=200, blank=True, null=True)
    completion_date = models.DateField(blank=True, null=True)
    details = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"