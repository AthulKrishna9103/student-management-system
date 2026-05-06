from django import forms

from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'first_name',
            'last_name',
            'admission_number',
            'email',
            'phone',
            'date_of_birth',
            'gender',
            'course',
            'year_level',
            'guardian_name',
            'guardian_phone',
            'address',
            'status',
            'enrolled_on',
        ]
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
            'enrolled_on': forms.DateInput(attrs={'type': 'date'}),
            'address': forms.Textarea(attrs={'rows': 4}),
        }
