# Streamlit Practice

Streamlit dashboards in production shape: caching, session state, AppTest coverage and Docker deployment.

A **practice** repository built for complete coverage of its topic: every
core subtopic has a lesson folder under `lessons/` containing

- **Detailed doc** (`README.md`) — concept explained, subtopics broken out,
  edge cases and pitfalls;
- **Runnable code** — a self-contained example you can execute today;
- **Practice assignment** — five required tasks (reproduce → break →
  variant → mutation-check → real-world twist), each with TDD/BDD
  acceptance criteria;
- **Real-world use case scenario** — how this exact topic is used in a
  real system, end to end.

## Curriculum — 15 topics, 100% of the core syllabus

| # | Topic (doc) | Code | Real-world scenario |
|---|---|---|---|
| 1 | [Streamlit execution model](lessons/01-streamlit-execution-model/README.md) | [code.py](lessons/01-streamlit-execution-model/code.py) | Dashboards that feel instant because expensive work is cached. |
| 2 | [Widgets and inputs](lessons/02-widgets-and-inputs/README.md) | [code.py](lessons/02-widgets-and-inputs/code.py) | Analytics tools non-programmers can drive safely. |
| 3 | [st.cache_data / st.cache_resource](lessons/03-st-cache-data-st-cache-resource/README.md) | [code.py](lessons/03-st-cache-data-st-cache-resource/code.py) | A model loaded once per session, not per click. |
| 4 | [Layout: columns, tabs, sidebar, containers](lessons/04-layout-columns-tabs-sidebar-containers/README.md) | [code.py](lessons/04-layout-columns-tabs-sidebar-containers/code.py) | Report pages stakeholders actually read. |
| 5 | [Charts: native, Plotly, Altair, PyDeck](lessons/05-charts-native-plotly-altair-pydeck/README.md) | [code.py](lessons/05-charts-native-plotly-altair-pydeck/code.py) | Map dashboards over delivery data (see practice/plot.py). |
| 6 | [Session state patterns](lessons/06-session-state-patterns/README.md) | [code.py](lessons/06-session-state-patterns/code.py) | Multi-step forms that survive reruns without losing input. |
| 7 | [Forms and batching interactions](lessons/07-forms-and-batching-interactions/README.md) | [code.py](lessons/07-forms-and-batching-interactions/code.py) | Parameter sweeps evaluated on one explicit Submit. |
| 8 | [File upload/download](lessons/08-file-upload-download/README.md) | [code.py](lessons/08-file-upload-download/code.py) | Users analysing their own CSVs without server risk. |
| 9 | [Secrets and config](lessons/09-secrets-and-config/README.md) | [code.py](lessons/09-secrets-and-config/code.py) | Apps deployable to Streamlit Cloud with scoped secrets. |
| 10 | [Auth patterns (survey)](lessons/10-auth-patterns-survey/README.md) | [code.py](lessons/10-auth-patterns-survey/code.py) | Internal tools gated beyond 'anyone with the link'. |
| 11 | [Multipage apps](lessons/11-multipage-apps/README.md) | [code.py](lessons/11-multipage-apps/code.py) | Suites of small tools under one navigation. |
| 12 | [Performance profiling](lessons/12-performance-profiling/README.md) | [code.py](lessons/12-performance-profiling/code.py) | A dashboard going from 6s to 400ms per interaction. |
| 13 | [Testing Streamlit apps](lessons/13-testing-streamlit-apps/README.md) | [code.py](lessons/13-testing-streamlit-apps/code.py) | CI catching a broken widget before deploy. |
| 14 | [Deploying: Docker + Streamlit Cloud](lessons/14-deploying-docker-streamlit-cloud/README.md) | [code.py](lessons/14-deploying-docker-streamlit-cloud/code.py) | One Dockerfile moving between local and cloud hosting. |
| 15 | [Capstone: data-explorer app](lessons/15-capstone-data-explorer-app/README.md) | [code.py](lessons/15-capstone-data-explorer-app/code.py) | A complete, shippable Streamlit application. |

## How to use this repo

1. Work top-to-bottom (lessons build on each other) or jump via the table.
2. Per lesson: read §1–§3, run the code (§4), complete every assignment
   task (§5), and self-check with §7.
3. Finish with the **capstone** below, which combines the final lessons:
- Lesson 13: Testing Streamlit apps
- Lesson 14: Deploying: Docker + Streamlit Cloud
- Lesson 15: Capstone: data-explorer app
4. Track progress by ticking lessons off — the coverage validator in
   `tests/` fails if any lesson is missing its doc, code, assignment or
   real-world section.

## Run / tests

```bash
pip install pytest
python -m pytest tests/ -q     # curriculum coverage validator (TDD/BDD)
```

## Run / deploy

`pip install -r requirements.txt && streamlit run app.py` locally. Deploy via the included `Dockerfile` (`docker build -t app .`) or Streamlit Community Cloud.

## Layout

```
lessons/NN-<topic>/README.md + code file   # one folder per topic
curriculum.json                            # machine-readable index (used by my_notes)
tests/test_curriculum_coverage.py          # coverage contract (TDD/BDD)
ORIGINAL_NOTES.md                          # pre-existing repo content, preserved if any
```

## Progress tracker

Copy this checklist into your notes and tick lessons off as you complete
their assignments (not merely read them):

- [ ] 01. Streamlit execution model
- [ ] 02. Widgets and inputs
- [ ] 03. st.cache_data / st.cache_resource
- [ ] 04. Layout: columns, tabs, sidebar, containers
- [ ] 05. Charts: native, Plotly, Altair, PyDeck
- [ ] 06. Session state patterns
- [ ] 07. Forms and batching interactions
- [ ] 08. File upload/download
- [ ] 09. Secrets and config
- [ ] 10. Auth patterns (survey)
- [ ] 11. Multipage apps
- [ ] 12. Performance profiling
- [ ] 13. Testing Streamlit apps
- [ ] 14. Deploying: Docker + Streamlit Cloud
- [ ] 15. Capstone: data-explorer app

## 🎯 Interview preparation — Top 50 Q&A

[INTERVIEW_QUESTIONS.md](INTERVIEW_QUESTIONS.md) — 50 actual interview questions with answers, code examples from the lessons, a rapid-fire revision table, common-mistakes table and a 7-day revision plan.

## 🗺️ Roadmap & time estimates

Estimated total study time: **~10 hours** (Foundation ≈30 min/lesson, Core ≈45 min, Advanced ≈60 min incl. assignments).
- **Foundation** — lessons 1–6
- **Core** — lessons 7–12
- **Advanced + Capstone** — lessons 13–15
- **Capstone** — combine the final lessons into one project (`lessons/CAPSTONE.md`)
- **Interview** — [INTERVIEW_QUESTIONS.md](INTERVIEW_QUESTIONS.md) Top-50, then [CHEAT_SHEET.md](CHEAT_SHEET.md) on the last day

```mermaid
flowchart LR
  A[Foundation lessons] --> B[Core lessons] --> C[Advanced lessons] --> D[Capstone project] --> E[Top-50 mock interview]
  E --> F[Cheat-sheet final revision]
```

## 🎯 Revision pack

- [CHEAT_SHEET.md](CHEAT_SHEET.md) — one-page hooks + mistakes table
- [flashcards.tsv](flashcards.tsv) — import into Anki/process any spaced-repetition app (Topic ⇥ Hook, then Q ⇥ A)
- `python3 quiz.py --count 10` — timed mock interview from the Top-50 (hides answers, self-scores)

## 🌐 Combined docs website

This project’s page on the combined practice-docs site: [my_notes site](https://github.com/ARtoRiAs10/my_notes/blob/main/site/Streamlit.html) (deploy the whole site from the `my_notes` repo — see its README).

## License

GPL-3.0 — see [LICENSE](LICENSE). Practice material: free to copy, adapt and share; keep the licence notice when you redistribute.
