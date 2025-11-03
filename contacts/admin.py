from django.contrib import admin

from .models import Contact

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'surname', 'tel', 'email', 'birthdate', 'updated']
    list_filter = ['author', 'created']
    search_fields = ['name', 'surname', 'tel', 'email']
    raw_id_fields = ['author']
    date_hierarchy = 'created'
    ordering = ['name', 'surname', '-created']
    show_facets = admin.ShowFacets.ALWAYS

