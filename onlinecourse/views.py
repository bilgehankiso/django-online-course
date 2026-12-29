from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponseRedirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.urls import reverse
from .models import Course, Enrollment, Question, Choice, Submission
import logging

logger = logging.getLogger(__name__)


def registration_request(request):
    context = {}
    if request.method == 'GET':
        return render(request, 'onlinecourse/user_registration_bootstrap.html', context)
    elif request.method == 'POST':
        from django.contrib.auth.models import User
        username = request.POST['username']
        password = request.POST['psw']
        first_name = request.POST['firstname']
        last_name = request.POST['lastname']
        user_exist = False
        try:
            User.objects.get(username=username)
            user_exist = True
        except Exception:
            logger.error("New user")
        if not user_exist:
            user = User.objects.create_user(
                username=username,
                first_name=first_name,
                last_name=last_name,
                password=password
            )
            login(request, user)
            return redirect("onlinecourse:index")
        else:
            context['message'] = "User already exists."
            return render(request, 'onlinecourse/user_registration_bootstrap.html', context)


def login_request(request):
    context = {}
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['psw']
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('onlinecourse:index')
        else:
            context['message'] = "Invalid username or password."
            return render(request, 'onlinecourse/user_login_bootstrap.html', context)
    else:
        return render(request, 'onlinecourse/user_login_bootstrap.html', context)


def logout_request(request):
    logout(request)
    return redirect('onlinecourse:index')


def index(request):
    context = {}
    if request.user.is_authenticated:
        courses = Course.objects.filter(
            enrollment__user=request.user
        )
        context['enrolled_courses'] = courses
    courses = Course.objects.all()
    context['courses'] = courses
    return render(request, 'onlinecourse/course_list_bootstrap.html', context)


def enroll(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    user = request.user
    is_enrolled = Enrollment.objects.filter(user=user, course=course).exists()
    if not is_enrolled and user.is_authenticated:
        Enrollment.objects.create(user=user, course=course, mode='honor')
        course.total_enrollment += 1
        course.save()
    return HttpResponseRedirect(
        reverse(viewname='onlinecourse:course_details', args=(course.id,))
    )


def course_details(request, course_id):
    context = {}
    course = get_object_or_404(Course, pk=course_id)
    context['course'] = course
    if request.user.is_authenticated:
        try:
            enrollment = Enrollment.objects.get(user=request.user, course=course)
            context['enrollment'] = enrollment
        except Enrollment.DoesNotExist:
            pass
    return render(request, 'onlinecourse/course_details_bootstrap.html', context)


def submit(request, course_id):
    user = request.user
    course = get_object_or_404(Course, pk=course_id)
    try:
        enrollment = Enrollment.objects.get(user=user, course=course)
    except Enrollment.DoesNotExist:
        return redirect('onlinecourse:index')

    submission = Submission.objects.create(enrollment=enrollment)
    submitted_answers = []
    for key, values in request.POST.items():
        if key.startswith('choice'):
            for value in request.POST.getlist(key):
                submitted_answers.append(int(value))

    choices = Choice.objects.filter(id__in=submitted_answers)
    submission.choices.set(choices)
    submission.save()

    return HttpResponseRedirect(
        reverse(
            viewname='onlinecourse:show_exam_result',
            args=(course_id, submission.id)
        )
    )


def show_exam_result(request, course_id, submission_id):
    context = {}
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(Submission, pk=submission_id)
    choices = submission.choices.all()

    total_score = 0
    questions = []
    for question in course.question_set.all():
        selected_ids = choices.filter(
            question=question
        ).values_list('id', flat=True)
        is_correct = question.is_get_score(selected_ids)
        if is_correct:
            total_score += question.grade
        questions.append({
            'question': question,
            'selected_choices': choices.filter(question=question),
            'is_correct': is_correct,
        })

    context['course'] = course
    context['submission'] = submission
    context['total_score'] = total_score
    context['questions'] = questions

    total_possible = sum(q.grade for q in course.question_set.all())
    context['total_possible'] = total_possible
    context['passed'] = total_score >= (total_possible * 0.7)

    return render(request, 'onlinecourse/exam_result_bootstrap.html', context)
