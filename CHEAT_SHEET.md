# Cheat Sheet — Streamlit Practice (one-page revision)

> Print this for last-day revision. Full details: lessons + INTERVIEW_QUESTIONS.md.

## Topic hooks (10-second recall)

| # | Topic | Hook | Lesson |
|---|---|---|---|
| 1 | Streamlit execution model | Apps rerun top-to-bottom on every interaction; caching is explicit | [lesson](lessons/01-streamlit-execution-model/README.md) |
| 2 | Widgets and inputs | Sliders/selectboxes/text inputs bound to state, and their rerun costs | [lesson](lessons/02-widgets-and-inputs/README.md) |
| 3 | st.cache_data / st.cache_resource | Memoising dataframes vs singletons (models, connections) | [lesson](lessons/03-st-cache-data-st-cache-resource/README.md) |
| 4 | Layout: columns, tabs, sidebar, containers | Composing readable pages without HTML soup | [lesson](lessons/04-layout-columns-tabs-sidebar-containers/README.md) |
| 5 | Charts: native, Plotly, Altair, PyDeck | Choosing chart libs and their serialisation costs | [lesson](lessons/05-charts-native-plotly-altair-pydeck/README.md) |
| 6 | Session state patterns | Initialising, guarding and namespacing session_state keys | [lesson](lessons/06-session-state-patterns/README.md) |
| 7 | Forms and batching interactions | st | [lesson](lessons/07-forms-and-batching-interactions/README.md) |
| 8 | File upload/download | BytesIO handling, size limits and type checks (OWASP) | [lesson](lessons/08-file-upload-download/README.md) |
| 9 | Secrets and config | st | [lesson](lessons/09-secrets-and-config/README.md) |
| 10 | Auth patterns (survey) | OIDC/query-param approaches and their limits | [lesson](lessons/10-auth-patterns-survey/README.md) |
| 11 | Multipage apps | pages/ routing and shared cached loaders | [lesson](lessons/11-multipage-apps/README.md) |
| 12 | Performance profiling | Callback costs, fragment reruns (@st | [lesson](lessons/12-performance-profiling/README.md) |
| 13 | Testing Streamlit apps | AppTest harness for widget logic without a browser | [lesson](lessons/13-testing-streamlit-apps/README.md) |
| 14 | Deploying: Docker + Streamlit Cloud | Requirements pinning, headless flags and health checks | [lesson](lessons/14-deploying-docker-streamlit-cloud/README.md) |
| 15 | Capstone: data-explorer app | Upload→clean→chart→download with caching, tests and a README runbook | [lesson](lessons/15-capstone-data-explorer-app/README.md) |

## Mistakes that cost marks

| Mistake | Why it hurts | Do instead |
|---|---|---|
| Skipping edge cases (empty/boundary inputs) | First test an interviewer adds | Test empty, single, duplicate, boundary cases first |
| Mutating shared input silently | Corrupts caller's data; hidden-test killer | Return new results; document mutation if it is the contract |
| Naming tools without an example | Sounds memorised, not practised | One concrete real-world example per concept (in §6 of each lesson) |
| No complexity/reliability sense | Senior roles ask 'what happens at 10× load?' | State cost, failure mode, and the guard/test for each |
| Not verifying by running/testing | 'Works on paper' fails live coding | Run it, add a test, show the output |

## The universal debugging order
1. Reproduce with the smallest failing input. 2. Isolate the layer. 3. Add a guard. 4. Lock it in with a test. — then re-run everything.
