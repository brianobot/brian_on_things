{#- Shared by llms.txt and llms-full.txt: who Brian is, built from the same data the site uses
    (resume/index.md for experience and skills, projects/index.md for featured work,
    [extra.socials] for contact links), so it never drifts from the pages people see. -#}
{%- set resume = get_page(path="resume/index.md") -%}
{%- set projects = get_page(path="projects/index.md") -%}
{%- set hire = get_page(path="hire/index.md") -%}
## Who Brian Obot is

{{ resume.extra.summary | trim }}

- **Name:** {{ config.author }}
- **Role:** {{ resume.extra.role }}
- **Based in:** Lagos, Nigeria. Works remotely with teams in the UK, the US and Canada.
- **Background:** B.Eng in Electrical and Electronics Engineering, turned backend software engineer.
- **Available for:** freelance and contract backend work in Python and Rust: [{{ hire.extra.seo_title | default(value=hire.title) }}]({{ hire.permalink }})
- **Resume:** [web version]({{ resume.permalink }}) · [PDF]({{ get_url(path=resume.extra.download_url, trailing_slash=false) }})
{%- for s in config.extra.socials %}{% if s.icon != "cv" %}
- **{{ s.name }}:** {% if s.icon == "email" %}{{ s.url | replace(from="mailto:", to="") }}{% else %}{{ s.url }}{% endif %}
{%- endif %}{% endfor %}

## Highlights
{% for h in resume.extra.highlights %}
- **{{ h.value }}**: {{ h.label }}
{%- endfor %}

## Skills
{% for s in resume.extra.skills %}
- **{{ s.category }}:** {{ s.items | join(sep=", ") }}
{%- endfor %}

## Work experience
{% for job in resume.extra.experience %}
### {{ job.role }}, {{ job.company }}

{{ job.dates }} · {{ job.location }}
{% for p in job.points %}
- {{ p }}
{%- endfor %}
{% endfor %}
## Education and certifications
{% for e in resume.extra.education %}
- {{ e.title }}, {{ e.place }} ({{ e.dates }})
{%- endfor %}

## Spoken languages
{% for l in resume.extra.languages %}
- {{ l.name }}: {{ l.level }}
{%- endfor %}

## Projects and open source
{% for f in projects.extra.featured %}
- **{{ f.name }}**{% if f.url %} ({{ f.url }}){% elif f.repo %} (https://github.com/{{ f.repo }}){% endif %}: {{ f.description }}
{%- endfor %}
- More on the [projects page]({{ projects.permalink }}) and [GitHub](https://github.com/{{ projects.extra.github_user }}).
