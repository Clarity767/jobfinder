import re
import html
import requests
from django.conf import settings

from .models import Vacancies


def clean_html(text):
    if not text:
        return ""
    text = str(text)
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def parse_job():
    API_KEY = settings.API_KEY
    url = f"https://jooble.org/api/{API_KEY}"
    added = 0

    for page in range(1, 6):
        response = requests.post(url, json={
            "keywords": "Python",
            "page": page,
        }, timeout=10)

        if response.status_code != 200:
            break

        jobs = response.json().get("jobs", [])
        
        if not jobs:
            break

        for job in jobs: 
            title = clean_html(job.get("title"))
            if not title:
                continue

            company = clean_html(job.get("company", "")) or "Не вказано"
            location_name = clean_html(job.get("location", "")) or "Не вказано"
            source_url = job.get("link", "")

            description_raw = clean_html(job.get("description", "")) or "Не вказано"
            description = description_raw[:1000]

            salary = 0
            salary_text = clean_html(job.get("salary", ""))
            numbers = re.findall(r"\d+", salary_text)
            if numbers:
                try:
                    salary = float(numbers[0])
                except ValueError:
                    salary = 0

            if source_url and Vacancies.objects.filter(source_url=source_url).exists():
                continue

            Vacancies.objects.create(
                title=title,
                company=company,
                description=description,
                salary=salary,
                location=location_name,
                source_url=source_url
            )
            added += 1

    return added