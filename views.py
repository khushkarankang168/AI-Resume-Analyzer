from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth import (
    authenticate,
    login,
    logout
)

from django.contrib.auth.models import User

from django.http import HttpResponse

from reportlab.pdfgen import canvas

from .models import Resume

from .resume_parser import (
    extract_text,
    analyze_resume
)


def dashboard(request):

    resumes = Resume.objects.all().order_by(
        '-uploaded_at'
    )

    return render(
        request,
        'analyzer/dashboard.html',
        {'resumes': resumes}
    )


def upload_resume(request):

    if request.method == 'POST':

        resume_file = request.FILES['resume']

        resume = Resume.objects.create(
            resume_file=resume_file
        )

        file_path = resume.resume_file.path

        text = extract_text(file_path)

        result = analyze_resume(text)

        resume.score = result['score']

        resume.role = result['role']

        resume.save()

        return render(
            request,
            'analyzer/results.html',
            {'result': result}
        )

    return render(
        request,
        'analyzer/upload.html'
    )


def login_user(request):

    if request.method == 'POST':

        username = request.POST['username']

        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('/')

    return render(
        request,
        'analyzer/login.html'
    )


def logout_user(request):

    logout(request)

    return redirect('/login/')


def register_user(request):

    if request.method == 'POST':

        username = request.POST['username']

        email = request.POST['email']

        password = request.POST['password']

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('/login/')

    return render(
        request,
        'analyzer/register.html'
    )


def download_report(request, id):

    resume = get_object_or_404(
        Resume,
        id=id
    )

    response = HttpResponse(
        content_type='application/pdf'
    )

    response['Content-Disposition'] = (
        f'attachment; filename="report_{id}.pdf"'
    )

    p = canvas.Canvas(response)

    p.setFont("Helvetica-Bold", 20)

    p.drawString(
        180,
        800,
        "AI Resume Report"
    )

    p.setFont("Helvetica", 14)

    p.drawString(
        100,
        740,
        f"Resume: {resume.resume_file}"
    )

    p.drawString(
        100,
        700,
        f"ATS Score: {resume.score}%"
    )

    p.drawString(
        100,
        660,
        f"Detected Role: {resume.role}"
    )

    p.drawString(
        100,
        620,
        f"Uploaded: {resume.uploaded_at}"
    )

    p.save()

    return response


def delete_resume(request, id):
    resume = get_object_or_404(
        Resume,
        id=id
    )

    resume.delete()

    return redirect('/')