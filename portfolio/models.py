from django.db import models
from ckeditor.fields import RichTextField
from resume.models import Skill

# Create your models here.
class ProjectQuerySet(models.QuerySet):
    def for_display(self):
        return self.order_by('order', 'id').prefetch_related('skills', 'project_contents__images')

class Project (models.Model):
    WEB = 'web'
    APP = 'app'
    PLATFORM_CHOICES = [
        (WEB, 'Web'),
        (APP, 'Mobile'),
    ]
    
    name = models.CharField(max_length=100)
    short_description = models.CharField(max_length=150)
    description = RichTextField(blank=True)
    thumbnail = models.ImageField(upload_to='portfolio/', blank=True, null=True)
    platform = models.CharField(max_length=10, choices=PLATFORM_CHOICES)
    skills = models.ManyToManyField(Skill)
    code_url = models.URLField(max_length=200, null=True, blank=True)
    project_url = models.URLField(max_length=200, null=True, blank=True)
    google_play_url = models.URLField(max_length=200, null=True, blank=True)
    appstore_url = models.URLField(max_length=200, null=True, blank=True)
    
    order = models.PositiveSmallIntegerField(default=0)

    objects = ProjectQuerySet.as_manager()

    def __str__(self):
        return self.name

    def screenshots(self):
        """Miniatura y, en las apps, dos capturas mas para completar la fila."""
        shots = [{'image': self.thumbnail, 'alt': self.name}] if self.thumbnail else []
        if self.platform == self.APP:
            images = [
                {'image': image.image, 'alt': content.title}
                for content in self.project_contents.all()
                for image in content.images.all()
            ]
            shots += images[:2]
        return shots
    
class ProjectContent(models.Model):
    project = models.ForeignKey(Project, related_name='project_contents', on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = RichTextField(blank=True)

    def __str__(self):
        return self.title

class ProjectContentImage(models.Model):
    projectContent = models.ForeignKey(ProjectContent, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='portfolio/carousel_images/')

    def __str__(self):
        return f"{self.projectContent.title} - Image"