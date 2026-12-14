---
category: AI literacy and workforce readiness
display_status: Course implementation
capabilities: [AI literacy, Curriculum design]
consulting_service: Learning and assessment design
featured: false
consulting_title: "Building AI literacy into your curriculum?"
consulting_body: "I help teams connect AI literacy goals with learning activities, assessment, and clear expectations for student AI use."
title: "UGS 302: Generative AI Literacy"
summary: "The design system behind a first-year signature course I'm teaching in Fall 2026: one course model drives the schedule graphics, rubrics, templates, and checks."
audience: "First-year students at UT Austin"
status: "in use"
link_mode: "walkthrough"
caveat: ""
paid_key: false
links:
  live: ""
  repo: ""
  repo_public_audited: false
downloads: []
request_key: false
screenshots:
  - { src: "/assets/snapshots/ugs-302-course-system/01-arc-map.png", alt: "A one-page timeline titled One semester, at a glance, marking graded milestones across the fall term and a line showing where AI use is permitted, required, or restricted.", caption: "The semester arc map: graded milestones, and how much AI use each part of the term allows." }
  - { src: "/assets/snapshots/ugs-302-course-system/02-deck.png", alt: "Title slide reading Character Research Brief: You chose a character. Now you need to know them well enough to write them.", caption: "Title slide for one of the course's assignment decks." }
  - { src: "/assets/snapshots/ugs-302-course-system/03-character-card.png", alt: "A character card for Ada Lovelace: why she is underacknowledged, three intellectual commitments, what AI got wrong about her, and evaluation questions tied to AI literacy.", caption: "An instructor example of the character cards students write." }
tools: []
division_of_labor: ""
dates: "Summer to Fall 2026"
relevant_to: ["Building with AI", "Turning strategy into learning sequences", "Changing course late", "Reflective practice"]
requirements: [R1, R2, R4, R8, R9, R3, R10]
aied_strands: [ai-literacy]
why_learning: "Students learn AI literacy by doing what the course is about: writing with AI and documenting how they did it. The prompt journal makes that process visible to them and to me, which is where the conversation about judgment starts."
order: 6
placeholder: false
---

## What I built

UGS 302 is a first-year signature course on generative AI literacy. Each student picks an under-acknowledged historical figure connected to their field and develops that character across three milestones: a proposal, a research brief, and a short narrative in which the character meets a contested AI scenario that their team has agreed on. Every milestone includes a prompt journal documenting how the student used AI.

Behind the course is a single course model, a file that defines every graded component: its weight, due date, AI-use condition, and what it depends on. The schedule graphics and a validation script are generated from that file, so the course can't quietly disagree with itself. Build scripts generate the decks, rubrics, templates, and character cards from the same sources.

I also built two Claude skills for students. One checks a draft section against the assignment's rules and reports what to fix. The other helps a team with its script: it reviews the team's blocking, suggests fixes, and drafts dialogue in each character's voice.

## How I built it

Before the term, I used a simulation that walked two student personas through the semester week by week, tracking workload, perceived learning, and enjoyment. Four rounds of that simulation shaped the design. One milestone was redesigned into a scenario-free character introduction, a co-authorship workshop was set for week 8, and a team milestone moved to week 11 with a 14-day window.

The rebuilt visual strategy opens with a table of what the first version got wrong and how each error was corrected.
