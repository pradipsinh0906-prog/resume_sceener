from django.shortcuts import render, redirect
from screener.models import Resume, JobDescription
from screener.utils import extract_text, get_score

def dashboard(request):
    return render(request, 'screener/results.html')  # your main page


def all_resumes(request):
    resumes = Resume.objects.all()
    return render(request, 'screener/all_resumes.html', {'resumes': resumes})


def jobs(request):
    jobs = JobDescription.objects.all()
    return render(request, 'screener/jobs.html', {'jobs': jobs})


def reports(request):
    return render(request, 'screener/reports.html')

def upload_view(request):
    if request.method == "POST":
        files = request.FILES.getlist('resumes')
        job_desc = request.POST.get('job_desc')

        job = JobDescription.objects.create(description=job_desc)

        for f in files:
            resume = Resume.objects.create(
                name=f.name,
                file=f
            )

            text = extract_text(resume.file.path)
            resume.extracted_text = text
            resume.save()

        return redirect('results')

    return render(request, 'screener/upload.html')


def results_view(request):
    job = JobDescription.objects.last()
    resumes = Resume.objects.all()

    results = []

    for r in resumes:
        score = get_score(job.description, r.extracted_text)
        results.append({
            'name': r.name,
            'score': score,
            'score_percent': score * 100
        })

    results = sorted(results, key=lambda x: x['score'], reverse=True)

    return render(request, 'screener/results.html', {'results': results})