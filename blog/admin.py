from django.contrib import admin
from .models import Table


# Customize admin site branding
admin.site.site_header = "Blog Admin"
admin.site.site_title = "Blog Admin"
admin.site.index_title = "Dashboard"


# Register your models here.
@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'short_text')
    list_display_links = ('id', 'name')
    search_fields = ('name', 'text')
    list_per_page = 20

    @admin.display(description='Article Preview')
    def short_text(self, obj):
        if len(obj.text) > 80:
            return obj.text[:80] + '...'
        return obj.text

    class Media:
        css = {
            'all': ('blog/css/admin_custom.css',)
        }