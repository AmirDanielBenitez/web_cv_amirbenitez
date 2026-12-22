from django.contrib import admin
from modeltranslation.admin import TranslationAdmin, TranslationTabularInline
from .models import Project, ProjectContent, ProjectContentImage

# Register your models here.
class ProjectContentImageInline(admin.TabularInline):
    model = ProjectContentImage
    extra = 1

class ProjectContentInline(TranslationTabularInline):
    model = ProjectContent
    extra = 1
    
class ProjectAdmin(TranslationAdmin):
    list_display = ('name', 'platform', 'order')
    list_editable = ('order',)
    list_filter = ('platform',)
    search_fields = ('name',)
    inlines = [ProjectContentInline]
    
class ProjectContentAdmin(TranslationAdmin):
    list_display = ('title', 'project')
    list_filter = ('project',)
    inlines = [ProjectContentImageInline]

class ProjectContentImageAdmin(admin.ModelAdmin):
    list_display = ('projectContent', 'image')
    
admin.site.register(Project, ProjectAdmin)
admin.site.register(ProjectContent, ProjectContentAdmin)
admin.site.register(ProjectContentImage, ProjectContentImageAdmin)