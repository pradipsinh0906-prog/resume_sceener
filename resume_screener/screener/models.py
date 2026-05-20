from django.db import models

class Resume(models.Model):
    name = models.CharField(max_length=255)
    file = models.FileField(upload_to='resumes/')
    extracted_text = models.TextField(blank=True)
    
    def __str__(self):
        return self.name
    
class JobDescription(models.Model):
    description = models.TextField()
    
    def __str__(self):
        return self.description[:50]  # Return the first 50 characters for display