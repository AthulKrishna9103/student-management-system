from django.contrib import admin

from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'admission_number',
        'full_name',
        'course',
        'year_level',
        'status',
        'enrolled_on',
    )
    list_filter = ('status', 'course', 'year_level', 'gender')
    search_fields = (
        'first_name',
        'last_name',
        'admission_number',
        'email',
        'guardian_name',
    )

# Register your models here.
