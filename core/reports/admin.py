from django.contrib import admin
from .models import Report, Category, Vote, ReportUpdate

# Register your models here.
class ReportAdmin(admin.ModelAdmin):
    model = Report
    list_display = ('title', 'created_by', 'category', 'status', 'created_at')
    list_filter = ('created_by', 'category', 'status')
    ordering = ('-created_at', )
    search_fields = ('title', 'description')

admin.site.register(Report, ReportAdmin)
admin.site.register(Category)
admin.site.register(Vote)
admin.site.register(ReportUpdate)