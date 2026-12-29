import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mysite.settings')
django.setup()

from django.contrib.auth import get_user_model
from onlinecourse.models import Course, Question, Choice

User = get_user_model()
admin_user = User.objects.get(username='admin')

# Create a course
course = Course.objects.create(name='Django Web Development', description='Learn Django.')

# Create questions and choices
q1 = Question.objects.create(course=course, content='What is Django?', grade=50)
Choice.objects.create(question=q1, content='A web framework', is_correct=True)
Choice.objects.create(question=q1, content='A database', is_correct=False)

q2 = Question.objects.create(course=course, content='What language is Django written in?', grade=50)
Choice.objects.create(question=q2, content='Python', is_correct=True)
Choice.objects.create(question=q2, content='Java', is_correct=False)

print("DB populated.")
