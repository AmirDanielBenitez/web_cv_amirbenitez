from modeltranslation.translator import register, TranslationOptions
from .models import PersonalData, SkillCategory, Experience, ExperienceItem, Education


@register(PersonalData)
class PersonalDataTranslationOptions(TranslationOptions):
    fields = ('short_description', 'about_me', 'cv_file')


@register(SkillCategory)
class SkillCategoryTranslationOptions(TranslationOptions):
    fields = ('name',)


@register(Experience)
class ExperienceTranslationOptions(TranslationOptions):
    fields = ('job_title', 'description')


@register(ExperienceItem)
class ExperienceItemTranslationOptions(TranslationOptions):
    fields = ('text',)


@register(Education)
class EducationTranslationOptions(TranslationOptions):
    fields = ('title', 'status')
