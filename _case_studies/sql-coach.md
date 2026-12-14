---
title: SQL Coach
short_title: SQL Coach
summary: An AI-supported SQL tutor that combines mastery-gated progression, scaffolded hints, and concept reports for MIS 302F learners.
audience: MIS 302F students
status: in use
display_status: Deployed application
category: AI systems and orchestration
capabilities: [Scaffolded learning, AI tutoring, Learner feedback]
featured: true
order: 2
link_mode: walkthrough
caveat: ""
paid_key: false
links:
  live: ""
  repo: https://github.com/jarosenblum/sql-coach-app
  repo_public_audited: true
downloads: []
request_key: false
screenshots:
  - src: /assets/snapshots/early/sql-coach.png
    alt: A SQL Coach session report from a developer test run showing eleven question scores and improvement across attempts.
    caption: Existing developer test report; no student data is shown.
  - src: /assets/sql-coach-learning.svg
    alt: Conceptual learning flow. A SQL task leads to a learner attempt and a mastery check. A learner who needs support receives scaffolded hints and retries; mastery allows progression.
    caption: Conceptual learning flow, based on the documented design; not a screenshot or implementation trace.
  - src: /assets/sql-coach-evidence.svg
    alt: Evidence distinctions for SQL Coach. Implemented features include mastery gates, fading hints, and concept reports. Course deployment is documented. Active usage and learning gains require separate evaluation.
    caption: Evidence map distinguishing implemented features, deployment context, and unresolved evaluation questions.
tools: [React, Python]
division_of_labor: Jason designed the learning approach and developed the application with AI assistance.
dates: Since Spring 2026
aied_strands: [assessment, ai-literacy]
why_learning: Learners receive structured support while progression remains tied to core mastery. Concept reports make areas for further practice visible.
consulting_title: Designing AI-supported practice for your learners?
consulting_body: I help connect learning goals, scaffolding, feedback, and human review in practical AI-supported learning systems.
consulting_service: Learning and assessment design
placeholder: false
---

## Challenge and constraints

SQL practice requires learners to demonstrate understanding, work through errors, and recognize where further practice is needed. The design combines AI support with explicit progression rules rather than treating a completed conversation as evidence of mastery.

## System design

SQL Coach uses React and Python. Its documented learning design combines mastery-gated progression, hints that fade question by question according to a written scaffolding plan, and concept scores in session reports. The diagrams above summarize these learning relationships; they do not claim to reproduce the application's internal architecture.

## Human judgment and governance

The learning sequence and scaffolding plan establish the instructional intent. AI support and concept reports inform practice; instructors remain responsible for interpreting evidence and evaluating whether the experience supports course goals.

## Implementation and evidence

The application has been deployed for MIS 302F since Spring 2026. The developer test report above shows question-level scores and changes across attempts. The existing portfolio documented the application, React/Python stack, mastery gating, fading hints, and concept reporting before this standalone case was created.

## Limitations and evaluation

Course availability does not establish active usage or learning gains. This case does not claim measured improvement in SQL learning, a verified active-user count, or a causal effect of the tutoring approach. Those require usage analysis and an appropriate learning evaluation.

## Transferable capabilities

Instructional scaffolding, explicit progression rules, AI-supported practice, and interpretable learning reports can inform professional learning and other skill-development contexts. Suitability depends on the task, the quality of feedback, and how mastery is defined.
