from django.contrib import messages
from django.db.models import Count, Q
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    TemplateView,
    UpdateView,
)

from .forms import StudentForm
from .models import Student


class DashboardView(TemplateView):
    template_name = 'students/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        students = Student.objects.all()
        context['total_students'] = students.count()
        context['active_students'] = students.filter(status=Student.Status.ACTIVE).count()
        context['courses_count'] = students.values('course').distinct().count()
        context['recent_students'] = students.order_by('-created_at')[:5]
        context['status_counts'] = students.values('status').annotate(total=Count('id'))
        return context


class StudentListView(ListView):
    model = Student
    template_name = 'students/student_list.html'
    context_object_name = 'students'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        self.query = self.request.GET.get('q', '').strip()
        self.status = self.request.GET.get('status', '').strip()
        self.course = self.request.GET.get('course', '').strip()

        if self.query:
            queryset = queryset.filter(
                Q(first_name__icontains=self.query)
                | Q(last_name__icontains=self.query)
                | Q(admission_number__icontains=self.query)
                | Q(email__icontains=self.query)
                | Q(guardian_name__icontains=self.query)
            )
        if self.status:
            queryset = queryset.filter(status=self.status)
        if self.course:
            queryset = queryset.filter(course=self.course)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.query
        context['selected_status'] = self.status
        context['selected_course'] = self.course
        context['statuses'] = Student.Status.choices
        context['courses'] = (
            Student.objects.order_by('course')
            .values_list('course', flat=True)
            .distinct()
        )
        return context


class StudentDetailView(DetailView):
    model = Student
    template_name = 'students/student_detail.html'


class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/student_form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Student record created.')
        return super().form_valid(form)


class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/student_form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Student record updated.')
        return super().form_valid(form)


class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'students/student_confirm_delete.html'
    success_url = reverse_lazy('students:list')

    def form_valid(self, form):
        messages.success(self.request, 'Student record deleted.')
        return super().form_valid(form)

# Create your views here.
