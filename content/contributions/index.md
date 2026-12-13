+++
title = "Contributions"
description = "Merged pull requests by Brian Obot to other people's projects (a Rust UI component registry, a typed Rust SDK for Polymarket, Bevy games and more), and the people who have contributed to his."
template = "contributions.html"
updated = 2026-12-13

[extra]
toc = true
github_user = "brianobot"

# Each [[extra.groups]] becomes a heading (and a table-of-contents entry).
# Each project lists the PRs worth naming; `more` adds a "+N more" link to
# every PR of yours on that repo, for routine ones like dev → main merges.
# A PR someone else wrote takes `by = "<github login>"`, shown as "by @login".

# ---- Open source --------------------------------------------------------
[[extra.groups]]
id = "open-source"
category = "Open source"
blurb = "Pull requests to public projects run by other people."

[[extra.groups.projects]]
repo = "rust-ui/ui"
description = "A Shadcn-inspired component registry for Rust, for building apps on web, desktop, iOS and Android."
language = "Rust"
prs = [
  { number = 5, title = "README improvements", date = 2026-03-31 },
]

[[extra.groups.projects]]
repo = "shyamtawli/devFind"
description = "A searchable platform where developers showcase their skills and find collaborators."
language = "JavaScript"
prs = [
  { number = 920, title = "Add Brian Obot", date = 2024-04-05 },
]

# ---- Collaborations -----------------------------------------------------
[[extra.groups]]
id = "collaborations"
category = "Collaborations"
blurb = "Projects I built alongside friends and other engineers."

[[extra.groups.projects]]
repo = "danielAsaboro/afterlist"
description = "Turns a family's own photos into a room-by-room insurance claim list, read on-device with Firebase AI Logic hybrid inference."
language = "TypeScript"
more = 1
prs = [
  { number = 2, title = "Cloud scan with per-batch consent, on-device search, Wi-Fi device linking", date = 2026-11-29 },
  { number = 1, title = "Firebase hybrid cloud setup and docs", date = 2026-11-25 },
]

[[extra.groups.projects]]
repo = "Rwinkah/poly-rc"
description = "A strongly typed Rust SDK for Polymarket's APIs."
language = "Rust"
more = 5
prs = [
  { number = 5, title = "More EventInfo fields, with unit tests", date = 2026-01-05 },
  { number = 1, title = "Pre-commit configuration and client design", date = 2026-01-02 },
]

[[extra.groups.projects]]
repo = "Personal-Bevy-Games/space_invaders_with_bevy"
description = "Space Invaders-style game built with the Bevy game engine."
language = "Rust"
more = 1
prs = [
  { number = 3, title = "Alien and player bullet interactions", date = 2025-07-09 },
  { number = 1, title = "Alien and player mechanics, resolution handling", date = 2025-07-04 },
]

[[extra.groups.projects]]
repo = "Personal-Bevy-Games/flappy_bird_with_bevy"
description = "Flappy Bird-style game built with the Bevy game engine."
language = "Rust"
more = 3
prs = [
  { number = 1, title = "Debug asset system", date = 2025-06-28 },
]

[[extra.groups.projects]]
repo = "fido1hn/Turbin3-Q1-2025"
description = "Proof of work for the Turbin3 Solana builder cohort, Q1 2025."
language = "TypeScript"
prs = [
  { number = 1, title = "Mutable vault state and improved withdrawals", date = 2025-03-01 },
]

[[extra.groups.projects]]
repo = "salvecom333/flag_dropdown_kivy"
description = "A Kivy spinner dropdown that shows the flags of 20 countries."
language = "Python"
prs = [
  { number = 1, title = "Move flag icons into their own folder", date = 2023-07-11 },
]

[[extra.groups.projects]]
repo = "engrajohnt/python-class-banking"
description = "A banking system modelled with Python classes."
language = "Python"
more = 1
prs = [
  { number = 1, title = "Update main.py", date = 2023-08-26 },
]

[[extra.groups.projects]]
repo = "Nathaniyell/Todo-CRUD-APP"
description = "A to-do CRUD app."
language = "JavaScript"
prs = [
  { number = 1, title = "Add ToDo component", date = 2022-11-22 },
]

# ---- Contributors to my projects ----------------------------------------
[[extra.groups]]
id = "contributors"
category = "Contributors to my projects"
blurb = "Pull requests other engineers have had merged into my repositories."

[[extra.groups.projects]]
repo = "brianobot/brid_enyata_hackathon_project"
description = "InterVerify, a business verification platform built as a team for the Enyata Hackathon 2026, using Interswitch's identity and payment APIs."
language = "JavaScript"
prs = [
  { number = 18, title = "README update", date = 2026-03-26, by = "Angelle-ace" },
  { number = 1, title = "Login, signup and landing pages", date = 2026-03-24, by = "ID-Inyang" },
]

[[extra.groups.projects]]
repo = "brianobot/fastapi-project-gen8"
description = "A command-line tool that generates clean, production-ready FastAPI project scaffolds."
language = "Python"
prs = [
  { number = 4, title = "Set the generated app's title, summary and version from user input", date = 2025-12-11, by = "Caldwell10" },
]
+++
