"""One page of US openings, with a separate keyless preview for development."""

import os
from urllib.parse import urlsplit

import requests


def fetch(*, sample=False):
    headers = {}
    params = {"limit": 100}
    if sample:
        endpoint = "https://api.thejobsapi.com/v1/demo/jobs"
    else:
        key = os.getenv("THEJOBSAPI_KEY", "").strip()
        if not key:
            return []
        endpoint = "https://api.thejobsapi.com/v1/jobs"
        headers["Authorization"] = f"Bearer {key}"
        params.update(
            country="US",
            title='devrel OR "developer advocate" OR '
            '"technical writer" OR marketing OR "community manager" OR SEO',
        )

    response = requests.get(
        endpoint, params=params, headers=headers, timeout=20, allow_redirects=False
    )
    if response.status_code != 200:
        raise RuntimeError(f"The Jobs API returned HTTP {response.status_code}")

    jobs = []
    for row in response.json()["jobs"]:
        url = row.get("url") or ""
        if (
            not row.get("title")
            or not row.get("organization")
            or not row.get("posted_at")
        ):
            continue
        if (
            row.get("country") != "US"
            or not url.startswith("https://")
            or not urlsplit(url).hostname
        ):
            continue
        locations = [p["label"] for p in row.get("locations") or [] if p.get("label")]
        location = "; ".join(locations) or "US"
        jobs.append(
            {
                "title": row["title"],
                "company": row["organization"],
                "location": f"Remote ({location})" if row.get("remote") else location,
                "url": url,
                "posted": row["posted_at"],
                "tags": [],
                "source": "The Jobs API",
            }
        )
    return jobs
