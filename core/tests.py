import datetime

from django.test import TestCase, override_settings

from portfolio.models import Project
from resume.models import Experience, ExperienceItem, Skill, SkillCategory

STATIC = 'django.contrib.staticfiles.storage.StaticFilesStorage'


@override_settings(STATICFILES_STORAGE=STATIC, SECURE_SSL_REDIRECT=False)
class PagesTests(TestCase):
    def test_pages_work_without_any_content(self):
        for url in ('/', '/es/', '/portfolio/', '/es/portfolio/'):
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)

    def test_missing_project_is_404(self):
        self.assertEqual(self.client.get('/portfolio/999').status_code, 404)

    def test_project_without_images_or_description(self):
        project = Project.objects.create(name='Solo', short_description='x', platform=Project.APP)
        self.assertContains(self.client.get('/'), 'Solo')
        self.assertEqual(self.client.get(f'/portfolio/{project.pk}').status_code, 200)

    def test_experience_is_grouped_by_area_with_data_first(self):
        job = Experience.objects.create(
            job_title_en='Developer', job_title_es='Desarrollador', company='Acme',
            start_date=datetime.date(2020, 1, 1), finish_date=datetime.date(2020, 12, 1))
        ExperienceItem.objects.create(experience=job, area='mobile', text_en='App', text_es='App', order=1)
        ExperienceItem.objects.create(experience=job, area='data', text_en='**SQL**', text_es='**SQL**', order=2)
        self.assertEqual([group['key'] for group in job.items_by_area()], ['data', 'mobile'])
        self.assertContains(self.client.get('/'), 'January – December 2020')
        response = self.client.get('/es/')
        self.assertContains(response, 'Enero – diciembre 2020')
        self.assertContains(response, 'Desarrollador en Acme')
        self.assertContains(response, '<strong>SQL</strong>')

    def test_skills_main_first_and_in_progress_last(self):
        category = SkillCategory.objects.create(name_en='Databases', area='data')
        SkillCategory.objects.create(name_en='Empty')
        Skill.objects.create(skill='SQL Server', category=category, in_progress=True)
        Skill.objects.create(skill='Firestore', category=category)
        Skill.objects.create(skill='SQL', category=category, main_skill=True)
        categories = self.client.get('/').context['skill_categories']
        self.assertEqual([c.name for c in categories], ['Databases'])
        self.assertEqual([s.skill for s in categories[0].skills.all()], ['SQL', 'Firestore', 'SQL Server'])
