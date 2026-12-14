from django.contrib import admin
from .models import Document

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):

    list_display = ('id','title', 'category', 'user', 'upload_date')

    list_filter = ('category', 'upload_date')

    search_fields = ('title', 'description')