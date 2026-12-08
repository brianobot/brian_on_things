+++
title = "Resume"
description = "Resume of Brian Obot, backend software engineer: four years building high-throughput APIs and data platforms in Python and Rust for fintech and AI products."
template = "resume.html"
updated = 2026-12-03

[extra]
toc = true
seo_title = "Brian Obot – Resume: Backend Software Engineer (Python, Rust, AWS)"
role = "Software Engineer (Backend) · Python · Rust · AWS"
# The "Download" button: the PDF in static/. Replace that file to update it.
download_url = "/brian-obot-resume.pdf"

summary = """
Software Engineer specializing in backend systems, with 4 years of experience building and scaling
high-throughput APIs and data platforms in Python and Rust for fintech and AI products. Currently Founder
and Lead Product Engineer at ReadPulse, building a web service monitor that watches endpoints, alerts the moment
one stops answering, and runs security checks on them. Electrical engineering background with a focus
on performance, reliability and observability.
"""

# ---- Highlights: what a reader should remember -------------------------
[[extra.highlights]]
value = "ReadPulse"
label = "Founder & Lead Product Engineer, building a web service monitor"

[[extra.highlights]]
value = "40k+"
label = "Monthly active users on a platform I led, across 5 products"

[[extra.highlights]]
value = "820 → <100 ms"
label = "p95 latency after moving hot paths to Rust"

[[extra.highlights]]
value = "99.99%"
label = "Availability held on core services"

# ---- Skills --------------------------------------------------------------
[[extra.skills]]
category = "Languages"
items = ["Python", "Rust", "Pylox", "PHP", "SQL", "JavaScript", "C", "C#"]

[[extra.skills]]
category = "Frameworks"
items = ["Django", "FastAPI", "Flask", "Axum", "Laravel", "Pydantic"]

[[extra.skills]]
category = "Data & Messaging"
items = ["PostgreSQL", "MySQL", "SQLite", "Redis", "Kafka", "RabbitMQ", "Celery", "Amazon SQS", "SQLAlchemy", "Alembic", "Django ORM"]

[[extra.skills]]
category = "Cloud & DevOps"
items = ["AWS (ECS, RDS, S3, SQS, CloudWatch)", "Google Cloud", "Kubernetes", "Terraform", "Docker", "GitHub Actions", "CI/CD", "Linux", "Nginx"]

[[extra.skills]]
category = "Observability & Testing"
items = ["Prometheus", "Grafana", "OpenTelemetry", "k6", "Pytest"]

[[extra.skills]]
category = "Architecture"
items = ["REST APIs", "WebSockets", "Event-driven", "Microservices", "Async programming", "SLO/SLI design", "ADRs"]

[[extra.skills]]
category = "AI & Automation"
items = ["LLM evaluation", "RLHF", "Claude Code", "Codex", "n8n"]

# ---- Work experience (newest first; the first one starts expanded) -------
[[extra.experience]]
company = "ReadPulse"
role = "Founder & Lead Product Engineer"
location = "Remote"
dates = "Oct 2026 – Present"
points = [
  "Founded and lead product engineering on ReadPulse, a web service monitor that watches your endpoints, alerts you the moment one stops answering, and runs security checks on them.",
]

[[extra.experience]]
company = "Plotweaver AI"
role = "Lead Backend Engineer"
location = "London, UK · Remote"
dates = "Mar 2025 – Oct 2026"
points = [
  "Led a team of 5 backend engineers (hired 2, mentored 2 from mid-level to senior) that shipped 5 user-facing products in 12 months; owned architecture decisions, code-review standards, on-call rotation and release planning.",
  "Designed the core platform in FastAPI and Rust (Axum) on AWS ECS, serving 40,000+ monthly active users at ~1,200 requests/sec peak with 99.99% availability.",
  "Re-implemented compute-heavy metrics endpoints in Rust, cutting p95 latency from 820 ms to under 100 ms and compute spend by ~30%.",
  "Sustained 1,000+ concurrent connections with async Rust and Python; validated 3x headroom with k6 load tests before each major launch.",
  "Standardized CI/CD on GitHub Actions and Terraform, cutting deploy time from 40 to 9 minutes and enabling ~15 zero-downtime releases a month.",
  "Introduced Prometheus, Grafana and OpenTelemetry tracing, bringing incident MTTR down from ~90 to ~25 minutes.",
]

[[extra.experience]]
company = "Turing"
role = "LLM Evaluation Engineer"
location = "Remote · Contract"
dates = "Jan 2025 – Feb 2025"
points = [
  "Evaluated and ranked 1,500+ LLM outputs (RLHF) on backend code-generation tasks and wrote 60+ gold-standard Python and Django reference solutions used in fine-tuning.",
  "Built ingestion, validation and review-workflow services for AI training pipelines processing 20,000+ samples a week, rejecting ~8% of malformed submissions before human review.",
]

[[extra.experience]]
company = "Blucera"
role = "Backend Engineer"
location = "Delaware, US · Remote"
dates = "Sep 2024 – Jan 2025 · Sep 2023 – Jan 2024"
points = [
  "Built Django backends for core banking and eVault services used by ~25,000 customers processing 150,000+ transactions a month, at 99.9% API uptime.",
  "Designed Kafka event-driven transaction processing with idempotent consumers, cutting notification latency from 4.0 s to 2.2 s.",
  "Re-architected Celery task queues on Redis with priority queues and batching, reducing report generation from 25 to 10 minutes.",
  "Wrote ADRs for 4 services and led the eVault design (encrypted storage, audit logging, RBAC), chairing weekly design reviews for a 6-person team.",
]

[[extra.experience]]
company = "MJD Fintech"
role = "Backend Engineer"
location = "London, UK · Remote, Contract"
dates = "Jan 2024 – Sep 2024"
points = [
  "Ramped up on Laravel in 3 weeks and led the migration of 60+ endpoints from Python with full feature parity, improving p95 response time from 520 ms to 365 ms.",
  "Eliminated the 12 slowest MySQL queries through tuning and indexing.",
]

[[extra.experience]]
company = "Learngual"
role = "Junior Software Engineer"
location = "Windsor, Canada · Remote"
dates = "Nov 2022 – Sep 2023"
points = [
  "Designed a Pydantic data-validation framework adopted across 8 services, blocking malformed data at service boundaries.",
  "Optimized async task processing on Redis and RabbitMQ, halving task latency from 6 s to 3 s for real-time operations.",
  "Built a Pytest suite (unit, integration and stress tests) that raised coverage from 62% to 95%.",
]

# ---- Education & certifications -----------------------------------------
[[extra.education]]
title = "B.Eng, Electrical and Electronics Engineering"
place = "Madonna University, Nigeria"
dates = "2017 – 2022"

[[extra.education]]
title = "AWS Certified Developer – Associate"
place = "Amazon Web Services"
dates = "2025"

[[extra.education]]
title = "Associate Cloud Engineer"
place = "Google Cloud"
dates = "2023"

[[extra.languages]]
name = "English"
level = "Native"

[[extra.languages]]
name = "French"
level = "Intermediate"

[[extra.languages]]
name = "Russian"
level = "Basic"
+++
