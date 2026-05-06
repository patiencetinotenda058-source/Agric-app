from django.contrib import admin

from .models import FarmerStory


@admin.register(FarmerStory)
class FarmerStoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'crop', 'location', 'created_at')
    search_fields = ('name', 'crop', 'location', 'question', 'message')
    list_filter = ('crop', 'created_at')
