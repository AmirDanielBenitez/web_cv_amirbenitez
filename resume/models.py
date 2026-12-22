import re

from django.db import models
from django.utils.formats import date_format
from django.utils.text import capfirst
from django.utils.html import escape
from django.utils.safestring import mark_safe
from django.utils.translation import get_language, gettext, gettext_lazy as _
from datetime import date
from solo.models import SingletonModel
from ckeditor.fields import RichTextField

# Create your models here.

class Area(models.TextChoices):
    """Professional area. Each one has its own color on the site."""
    DATA = 'data', _("Data")
    MOBILE = 'mobile', _("Mobile")
    BACKEND = 'backend', _("Backend and web")
    TOOLS = 'tools', _("Tools")

class PersonalData(SingletonModel):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    birthday = models.DateField(blank=True, null=True)
    nacionality = models.CharField(max_length=100, null=True)
    about_me = models.TextField(blank=True)
    short_description = models.TextField(blank=True, max_length=200)
    profile_picture = models.ImageField(upload_to='profile/', blank=True, null=True)
    cv_file = models.FileField(upload_to='cv/', blank=True, null=True)
    class Meta:
        verbose_name = "My personal data"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def calculate_age(self):
        today = date.today()
        age = today.year - self.birthday.year - ((today.month, today.day) < (self.birthday.month, self.birthday.day))
        return age

class SkillCategoryQuerySet(models.QuerySet):
    def with_skills(self):
        """Categorias que tienen skills: primero las principales, al final las en curso."""
        skills = Skill.objects.order_by('in_progress', '-main_skill', 'id')
        return self.filter(skills__isnull=False).distinct().prefetch_related(
            models.Prefetch('skills', queryset=skills))

class SkillCategory(models.Model):
    name = models.CharField(max_length=100)
    area = models.CharField(max_length=10, choices=Area.choices, default=Area.TOOLS)
    order = models.PositiveSmallIntegerField(default=0)

    objects = SkillCategoryQuerySet.as_manager()

    class Meta:
        ordering = ['order', 'id']
        verbose_name_plural = "Skill categories"

    def __str__(self):
        return self.name

class Skill(models.Model):
    skill = models.CharField(max_length=100)
    category = models.ForeignKey(SkillCategory, related_name='skills', on_delete=models.SET_NULL, blank=True, null=True)
    main_skill = models.BooleanField(default=False)
    in_progress = models.BooleanField(default=False, help_text="Still learning it")
    logo = models.ImageField(upload_to='skills/', blank=True, null=True)
    
    def __str__(self):
        return f"{self.skill}"

class Experience(models.Model):
    job_title = models.CharField(max_length=150)
    company = models.CharField(max_length=100)
    # Reemplazado por ExperienceItem. Borrar cuando el contenido nuevo este publicado.
    description = RichTextField(blank=True)
    start_date = models.DateField(blank=True, null=True)
    finish_date = models.DateField(blank=True, null=True)
    current_job = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.job_title} {self.company}"
    
    def period(self):
        """Por ejemplo "January 2021 – today" o "January – December 2020"."""
        if not self.start_date:
            return ''
        start = capfirst(date_format(self.start_date, "F Y"))
        if self.current_job or not self.finish_date:
            return f"{start} – {gettext('today')}"
        if self.start_date.year == self.finish_date.year:
            start = capfirst(date_format(self.start_date, "F"))
        finish = date_format(self.finish_date, "F Y")
        if get_language() == 'es':
            finish = finish.lower()
        return f"{start} – {finish}"

    def items_by_area(self):
        items = list(self.items.all())
        groups = []
        for key, label in Area.choices:
            in_area = [item for item in items if item.area == key]
            if in_area:
                groups.append({'key': key, 'label': label, 'items': in_area})
        return groups

class ExperienceItem(models.Model):
    experience = models.ForeignKey(Experience, related_name='items', on_delete=models.CASCADE)
    area = models.CharField(max_length=10, choices=Area.choices, default=Area.MOBILE)
    text = models.TextField(help_text="Use **double asterisks** for bold")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.text.replace('**', '')[:80]

    def text_html(self):
        return mark_safe(re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', escape(self.text)))

class Education(models.Model):
    title = models.CharField(max_length=150)
    institution = models.CharField(max_length=150)
    status = models.CharField(max_length=100, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']
        verbose_name_plural = "Education"

    def __str__(self):
        return f"{self.title} {self.institution}"
