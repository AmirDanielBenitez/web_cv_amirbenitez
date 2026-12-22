from django.contrib import admin
from .models import PersonalData, Skill, SkillCategory, Experience, ExperienceItem, Education
from modeltranslation.admin import TranslationAdmin, TranslationStackedInline
from solo.admin import SingletonModelAdmin

# Register your models here.    
class PersonalDataAdmin(TranslationAdmin, SingletonModelAdmin):
    pass

admin.site.register(PersonalData, PersonalDataAdmin)

class SkillCategoryAdmin(TranslationAdmin):
    list_display = ('name', 'area', 'order')
    list_editable = ('area', 'order')

admin.site.register(SkillCategory, SkillCategoryAdmin)

class SkillAdmin(admin.ModelAdmin):
    list_display = ('skill', 'category', 'main_skill', 'in_progress')
    list_filter = ('category', 'main_skill', 'in_progress')
    search_fields = ('skill',)

admin.site.register(Skill, SkillAdmin)

class ExperienceItemInline(TranslationStackedInline):
    model = ExperienceItem
    extra = 0

class ExperienceAdmin(TranslationAdmin):
    list_display = ('job_title', 'company', 'start_date', 'finish_date', 'current_job')
    list_filter = ('current_job',)
    search_fields = ('job_title', 'company')
    exclude = ('description',)
    inlines = [ExperienceItemInline]

admin.site.register(Experience, ExperienceAdmin)

class EducationAdmin(TranslationAdmin):
    list_display = ('title', 'institution', 'status', 'order')

admin.site.register(Education, EducationAdmin)
