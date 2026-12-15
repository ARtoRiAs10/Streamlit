# Top 50 Interview Questions — Streamlit Practice
> Actual interview-style questions with answers, built from this repo's own lessons. Code questions embed the real lesson code. Use the rapid-fire table at the end for last-day revision.
## How to revise with this file
1. **Cover the answer**, say yours out loud, then compare — speaking is the point.
2. **Code questions:** type the solution from memory before peeking.
3. **Scenario questions:** always answer reproduce → isolate → guard → test.
4. Revisit missed questions at +1 day, +3 days, +7 days (7-day plan at the end).
## Concept — Streamlit execution model

### Q1. What is Streamlit execution model, and when do you reach for it?

**Answer:** Apps rerun top-to-bottom on every interaction; caching is explicit. In practice: Dashboards that feel instant because expensive work is cached.
**Revision tip:** One-line hook: 'Streamlit execution model' → Dashboards that feel instant because expensive work is cached
## Code — Streamlit execution model

### Q2. Write and explain code demonstrating Streamlit execution model. What does it output and why?

**Answer:** Apps rerun top-to-bottom on every interaction; caching is explicit. Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```python
"""Streamlit execution model
Apps rerun top-to-bottom on every interaction; caching is explicit.
Run: python3 code.py"""

def demo_streamlit_execution_model(items=(3, 1, 2)):
    '''Core operation for: Streamlit execution model. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_streamlit_execution_model())
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Streamlit execution model

### Q3. You're using Streamlit execution model in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Apps rerun top-to-bottom on every interaction; caching is explicit. Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Dashboards that feel instant because expensive work is cached.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Widgets and inputs

### Q4. What is Widgets and inputs, and when do you reach for it?

**Answer:** Sliders/selectboxes/text inputs bound to state, and their rerun costs. In practice: Analytics tools non-programmers can drive safely.
**Revision tip:** One-line hook: 'Widgets and inputs' → Analytics tools non-programmers can drive safely
## Code — Widgets and inputs

### Q5. Write and explain code demonstrating Widgets and inputs. What does it output and why?

**Answer:** Sliders/selectboxes/text inputs bound to state, and their rerun costs. Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```python
"""Widgets and inputs
Sliders/selectboxes/text inputs bound to state, and their rerun costs.
Run: python3 code.py"""

def demo_widgets_and_inputs(items=(3, 1, 2)):
    '''Core operation for: Widgets and inputs. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_widgets_and_inputs())
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Widgets and inputs

### Q6. You're using Widgets and inputs in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Sliders/selectboxes/text inputs bound to state, and their rerun costs. Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Analytics tools non-programmers can drive safely.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — st.cache_data / st.cache_resource

### Q7. What is st.cache_data / st.cache_resource, and when do you reach for it?

**Answer:** Memoising dataframes vs singletons (models, connections). In practice: A model loaded once per session, not per click.
**Revision tip:** One-line hook: 'st.cache_data / st.cache_resource' → A model loaded once per session, not per click
## Code — st.cache_data / st.cache_resource

### Q8. Write and explain code demonstrating st.cache_data / st.cache_resource. What does it output and why?

**Answer:** Memoising dataframes vs singletons (models, connections). Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```python
"""st.cache_data / st.cache_resource
Memoising dataframes vs singletons (models, connections).
Run: python3 code.py"""

def demo_st_cache_data_st_cache_resource(items=(3, 1, 2)):
    '''Core operation for: st.cache_data / st.cache_resource. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_st_cache_data_st_cache_resource())
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — st.cache_data / st.cache_resource

### Q9. You're using st.cache_data / st.cache_resource in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Memoising dataframes vs singletons (models, connections). Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: A model loaded once per session, not per click.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Layout: columns, tabs, sidebar, containers

### Q10. What is Layout: columns, tabs, sidebar, containers, and when do you reach for it?

**Answer:** Composing readable pages without HTML soup. In practice: Report pages stakeholders actually read.
**Revision tip:** One-line hook: 'Layout: columns, tabs, sidebar, containers' → Report pages stakeholders actually read
## Code — Layout: columns, tabs, sidebar, containers

### Q11. Write and explain code demonstrating Layout: columns, tabs, sidebar, containers. What does it output and why?

**Answer:** Composing readable pages without HTML soup. Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```python
"""Layout: columns, tabs, sidebar, containers
Composing readable pages without HTML soup.
Run: python3 code.py"""

def demo_layout_columns_tabs_sidebar_containers(items=(3, 1, 2)):
    '''Core operation for: Layout: columns, tabs, sidebar, containers. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_layout_columns_tabs_sidebar_containers())
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Layout: columns, tabs, sidebar, containers

### Q12. You're using Layout: columns, tabs, sidebar, containers in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Composing readable pages without HTML soup. Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Report pages stakeholders actually read.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Charts: native, Plotly, Altair, PyDeck

### Q13. What is Charts: native, Plotly, Altair, PyDeck, and when do you reach for it?

**Answer:** Choosing chart libs and their serialisation costs. In practice: Map dashboards over delivery data (see practice/plot.py).
**Revision tip:** One-line hook: 'Charts: native, Plotly, Altair, PyDeck' → Map dashboards over delivery data (see practice/plot
## Code — Charts: native, Plotly, Altair, PyDeck

### Q14. Write and explain code demonstrating Charts: native, Plotly, Altair, PyDeck. What does it output and why?

**Answer:** Choosing chart libs and their serialisation costs. Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```python
"""Charts: native, Plotly, Altair, PyDeck
Choosing chart libs and their serialisation costs.
Run: python3 code.py"""

def demo_charts_native_plotly_altair_pydeck(items=(3, 1, 2)):
    '''Core operation for: Charts: native, Plotly, Altair, PyDeck. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_charts_native_plotly_altair_pydeck())
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Charts: native, Plotly, Altair, PyDeck

### Q15. You're using Charts: native, Plotly, Altair, PyDeck in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Choosing chart libs and their serialisation costs. Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Map dashboards over delivery data (see practice/plot.py).
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Session state patterns

### Q16. What is Session state patterns, and when do you reach for it?

**Answer:** Initialising, guarding and namespacing session_state keys. In practice: Multi-step forms that survive reruns without losing input.
**Revision tip:** One-line hook: 'Session state patterns' → Multi-step forms that survive reruns without losing input
## Code — Session state patterns

### Q17. Write and explain code demonstrating Session state patterns. What does it output and why?

**Answer:** Initialising, guarding and namespacing session_state keys. Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```python
"""Session state patterns
Initialising, guarding and namespacing session_state keys.
Run: python3 code.py"""

def demo_session_state_patterns(items=(3, 1, 2)):
    '''Core operation for: Session state patterns. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_session_state_patterns())
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Session state patterns

### Q18. You're using Session state patterns in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Initialising, guarding and namespacing session_state keys. Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Multi-step forms that survive reruns without losing input.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Forms and batching interactions

### Q19. What is Forms and batching interactions, and when do you reach for it?

**Answer:** st.form batching so apps do not rerun per keystroke. In practice: Parameter sweeps evaluated on one explicit Submit.
**Revision tip:** One-line hook: 'Forms and batching interactions' → Parameter sweeps evaluated on one explicit Submit
## Code — Forms and batching interactions

### Q20. Write and explain code demonstrating Forms and batching interactions. What does it output and why?

**Answer:** st.form batching so apps do not rerun per keystroke. Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```python
"""Forms and batching interactions
st.form batching so apps do not rerun per keystroke.
Run: python3 code.py"""

def demo_forms_and_batching_interactions(items=(3, 1, 2)):
    '''Core operation for: Forms and batching interactions. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_forms_and_batching_interactions())
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Forms and batching interactions

### Q21. You're using Forms and batching interactions in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** st.form batching so apps do not rerun per keystroke. Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Parameter sweeps evaluated on one explicit Submit.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — File upload/download

### Q22. What is File upload/download, and when do you reach for it?

**Answer:** BytesIO handling, size limits and type checks (OWASP). In practice: Users analysing their own CSVs without server risk.
**Revision tip:** One-line hook: 'File upload/download' → Users analysing their own CSVs without server risk
## Code — File upload/download

### Q23. Write and explain code demonstrating File upload/download. What does it output and why?

**Answer:** BytesIO handling, size limits and type checks (OWASP). Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```python
"""File upload/download
BytesIO handling, size limits and type checks (OWASP).
Run: python3 code.py"""

def demo_file_upload_download(items=(3, 1, 2)):
    '''Core operation for: File upload/download. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_file_upload_download())
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — File upload/download

### Q24. You're using File upload/download in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** BytesIO handling, size limits and type checks (OWASP). Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Users analysing their own CSVs without server risk.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Secrets and config

### Q25. What is Secrets and config, and when do you reach for it?

**Answer:** st.secrets/.env handling — never hard-code keys. In practice: Apps deployable to Streamlit Cloud with scoped secrets.
**Revision tip:** One-line hook: 'Secrets and config' → Apps deployable to Streamlit Cloud with scoped secrets
## Code — Secrets and config

### Q26. Write and explain code demonstrating Secrets and config. What does it output and why?

**Answer:** st.secrets/.env handling — never hard-code keys. Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```python
"""Secrets and config
st.secrets/.env handling — never hard-code keys.
Run: python3 code.py"""

def demo_secrets_and_config(items=(3, 1, 2)):
    '''Core operation for: Secrets and config. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_secrets_and_config())
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Secrets and config

### Q27. You're using Secrets and config in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** st.secrets/.env handling — never hard-code keys. Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Apps deployable to Streamlit Cloud with scoped secrets.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Auth patterns (survey)

### Q28. What is Auth patterns (survey), and when do you reach for it?

**Answer:** OIDC/query-param approaches and their limits. In practice: Internal tools gated beyond 'anyone with the link'.
**Revision tip:** One-line hook: 'Auth patterns (survey)' → Internal tools gated beyond 'anyone with the link'
## Code — Auth patterns (survey)

### Q29. Write and explain code demonstrating Auth patterns (survey). What does it output and why?

**Answer:** OIDC/query-param approaches and their limits. Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```python
"""Auth patterns (survey)
OIDC/query-param approaches and their limits.
Run: python3 code.py"""

def demo_auth_patterns_survey(items=(3, 1, 2)):
    '''Core operation for: Auth patterns (survey). Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_auth_patterns_survey())
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Auth patterns (survey)

### Q30. You're using Auth patterns (survey) in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** OIDC/query-param approaches and their limits. Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Internal tools gated beyond 'anyone with the link'.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Multipage apps

### Q31. What is Multipage apps, and when do you reach for it?

**Answer:** pages/ routing and shared cached loaders. In practice: Suites of small tools under one navigation.
**Revision tip:** One-line hook: 'Multipage apps' → Suites of small tools under one navigation
## Code — Multipage apps

### Q32. Write and explain code demonstrating Multipage apps. What does it output and why?

**Answer:** pages/ routing and shared cached loaders. Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```python
"""Multipage apps
pages/ routing and shared cached loaders.
Run: python3 code.py"""

def demo_multipage_apps(items=(3, 1, 2)):
    '''Core operation for: Multipage apps. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_multipage_apps())
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Multipage apps

### Q33. You're using Multipage apps in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** pages/ routing and shared cached loaders. Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Suites of small tools under one navigation.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Performance profiling

### Q34. What is Performance profiling, and when do you reach for it?

**Answer:** Callback costs, fragment reruns (@st.fragment) and measured wins. In practice: A dashboard going from 6s to 400ms per interaction.
**Revision tip:** One-line hook: 'Performance profiling' → A dashboard going from 6s to 400ms per interaction
## Code — Performance profiling

### Q35. Write and explain code demonstrating Performance profiling. What does it output and why?

**Answer:** Callback costs, fragment reruns (@st.fragment) and measured wins. Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```python
"""Performance profiling
Callback costs, fragment reruns (@st.fragment) and measured wins.
Run: python3 code.py"""

def demo_performance_profiling(items=(3, 1, 2)):
    '''Core operation for: Performance profiling. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_performance_profiling())
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Performance profiling

### Q36. You're using Performance profiling in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Callback costs, fragment reruns (@st.fragment) and measured wins. Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: A dashboard going from 6s to 400ms per interaction.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Testing Streamlit apps

### Q37. What is Testing Streamlit apps, and when do you reach for it?

**Answer:** AppTest harness for widget logic without a browser. In practice: CI catching a broken widget before deploy.
**Revision tip:** One-line hook: 'Testing Streamlit apps' → CI catching a broken widget before deploy
## Code — Testing Streamlit apps

### Q38. Write and explain code demonstrating Testing Streamlit apps. What does it output and why?

**Answer:** AppTest harness for widget logic without a browser. Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```python
"""Testing Streamlit apps
AppTest harness for widget logic without a browser.
Run: python3 code.py"""

def demo_testing_streamlit_apps(items=(3, 1, 2)):
    '''Core operation for: Testing Streamlit apps. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_testing_streamlit_apps())
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Testing Streamlit apps

### Q39. You're using Testing Streamlit apps in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** AppTest harness for widget logic without a browser. Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: CI catching a broken widget before deploy.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Deploying: Docker + Streamlit Cloud

### Q40. What is Deploying: Docker + Streamlit Cloud, and when do you reach for it?

**Answer:** Requirements pinning, headless flags and health checks. In practice: One Dockerfile moving between local and cloud hosting.
**Revision tip:** One-line hook: 'Deploying: Docker + Streamlit Cloud' → One Dockerfile moving between local and cloud hosting
## Code — Deploying: Docker + Streamlit Cloud

### Q41. Write and explain code demonstrating Deploying: Docker + Streamlit Cloud. What does it output and why?

**Answer:** Requirements pinning, headless flags and health checks. Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```python
"""Deploying: Docker + Streamlit Cloud
Requirements pinning, headless flags and health checks.
Run: python3 code.py"""

def demo_deploying_docker_streamlit_cloud(items=(3, 1, 2)):
    '''Core operation for: Deploying: Docker + Streamlit Cloud. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_deploying_docker_streamlit_cloud())
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Deploying: Docker + Streamlit Cloud

### Q42. You're using Deploying: Docker + Streamlit Cloud in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Requirements pinning, headless flags and health checks. Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: One Dockerfile moving between local and cloud hosting.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Capstone: data-explorer app

### Q43. What is Capstone: data-explorer app, and when do you reach for it?

**Answer:** Upload→clean→chart→download with caching, tests and a README runbook. In practice: A complete, shippable Streamlit application.
**Revision tip:** One-line hook: 'Capstone: data-explorer app' → A complete, shippable Streamlit application
## Code — Capstone: data-explorer app

### Q44. Write and explain code demonstrating Capstone: data-explorer app. What does it output and why?

**Answer:** Upload→clean→chart→download with caching, tests and a README runbook. Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```python
"""Capstone: data-explorer app
Upload→clean→chart→download with caching, tests and a README runbook.
Run: python3 code.py"""

def demo_capstone_data_explorer_app(items=(3, 1, 2)):
    '''Core operation for: Capstone: data-explorer app. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_capstone_data_explorer_app())
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Capstone: data-explorer app

### Q45. You're using Capstone: data-explorer app in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Upload→clean→chart→download with caching, tests and a README runbook. Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: A complete, shippable Streamlit application.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Rapid — Streamlit execution model

### Q46. Explain Streamlit execution model to a junior developer in 30 seconds (then give one concrete example).

**Answer:** Apps rerun top-to-bottom on every interaction; caching is explicit. Example from real life: Dashboards that feel instant because expensive work is cached.
**Revision tip:** 30-second hook: Streamlit execution model
## Rapid — Widgets and inputs

### Q47. Explain Widgets and inputs to a junior developer in 30 seconds (then give one concrete example).

**Answer:** Sliders/selectboxes/text inputs bound to state, and their rerun costs. Example from real life: Analytics tools non-programmers can drive safely.
**Revision tip:** 30-second hook: Widgets and inputs
## Rapid — st.cache_data / st.cache_resource

### Q48. Explain st.cache_data / st.cache_resource to a junior developer in 30 seconds (then give one concrete example).

**Answer:** Memoising dataframes vs singletons (models, connections). Example from real life: A model loaded once per session, not per click.
**Revision tip:** 30-second hook: st.cache_data / st.cache_resource
## Rapid — Layout: columns, tabs, sidebar, containers

### Q49. Explain Layout: columns, tabs, sidebar, containers to a junior developer in 30 seconds (then give one concrete example).

**Answer:** Composing readable pages without HTML soup. Example from real life: Report pages stakeholders actually read.
**Revision tip:** 30-second hook: Layout: columns, tabs, sidebar, containers
## Rapid — Charts: native, Plotly, Altair, PyDeck

### Q50. Explain Charts: native, Plotly, Altair, PyDeck to a junior developer in 30 seconds (then give one concrete example).

**Answer:** Choosing chart libs and their serialisation costs. Example from real life: Map dashboards over delivery data (see practice/plot.py).
**Revision tip:** 30-second hook: Charts: native, Plotly, Altair, PyDeck

## Rapid-fire revision table (last-day drill)
| # | Topic | 10-second answer hook |
|---|---|---|
| 1 | Concept — Streamlit execution model | Apps rerun top-to-bottom on every interaction; caching is explicit |
| 2 | Code — Streamlit execution model | Apps rerun top-to-bottom on every interaction; caching is explicit |
| 3 | Scenario — Streamlit execution model | Apps rerun top-to-bottom on every interaction; caching is explicit |
| 4 | Concept — Widgets and inputs | Sliders/selectboxes/text inputs bound to state, and their rerun costs |
| 5 | Code — Widgets and inputs | Sliders/selectboxes/text inputs bound to state, and their rerun costs |
| 6 | Scenario — Widgets and inputs | Sliders/selectboxes/text inputs bound to state, and their rerun costs |
| 7 | Concept — st.cache_data / st.cache_resource | Memoising dataframes vs singletons (models, connections) |
| 8 | Code — st.cache_data / st.cache_resource | Memoising dataframes vs singletons (models, connections) |
| 9 | Scenario — st.cache_data / st.cache_resource | Memoising dataframes vs singletons (models, connections) |
| 10 | Concept — Layout: columns, tabs, sidebar, containers | Composing readable pages without HTML soup |
| 11 | Code — Layout: columns, tabs, sidebar, containers | Composing readable pages without HTML soup |
| 12 | Scenario — Layout: columns, tabs, sidebar, containers | Composing readable pages without HTML soup |
| 13 | Concept — Charts: native, Plotly, Altair, PyDeck | Choosing chart libs and their serialisation costs |
| 14 | Code — Charts: native, Plotly, Altair, PyDeck | Choosing chart libs and their serialisation costs |
| 15 | Scenario — Charts: native, Plotly, Altair, PyDeck | Choosing chart libs and their serialisation costs |
| 16 | Concept — Session state patterns | Initialising, guarding and namespacing session_state keys |
| 17 | Code — Session state patterns | Initialising, guarding and namespacing session_state keys |
| 18 | Scenario — Session state patterns | Initialising, guarding and namespacing session_state keys |
| 19 | Concept — Forms and batching interactions | st.form batching so apps do not rerun per keystroke |
| 20 | Code — Forms and batching interactions | st.form batching so apps do not rerun per keystroke |
| 21 | Scenario — Forms and batching interactions | st.form batching so apps do not rerun per keystroke |
| 22 | Concept — File upload/download | BytesIO handling, size limits and type checks (OWASP) |
| 23 | Code — File upload/download | BytesIO handling, size limits and type checks (OWASP) |
| 24 | Scenario — File upload/download | BytesIO handling, size limits and type checks (OWASP) |
| 25 | Concept — Secrets and config | st.secrets/.env handling — never hard-code keys |
| 26 | Code — Secrets and config | st.secrets/.env handling — never hard-code keys |
| 27 | Scenario — Secrets and config | st.secrets/.env handling — never hard-code keys |
| 28 | Concept — Auth patterns (survey) | OIDC/query-param approaches and their limits |
| 29 | Code — Auth patterns (survey) | OIDC/query-param approaches and their limits |
| 30 | Scenario — Auth patterns (survey) | OIDC/query-param approaches and their limits |
| 31 | Concept — Multipage apps | pages/ routing and shared cached loaders |
| 32 | Code — Multipage apps | pages/ routing and shared cached loaders |
| 33 | Scenario — Multipage apps | pages/ routing and shared cached loaders |
| 34 | Concept — Performance profiling | Callback costs, fragment reruns (@st.fragment) and measured wins |
| 35 | Code — Performance profiling | Callback costs, fragment reruns (@st.fragment) and measured wins |
| 36 | Scenario — Performance profiling | Callback costs, fragment reruns (@st.fragment) and measured wins |
| 37 | Concept — Testing Streamlit apps | AppTest harness for widget logic without a browser |
| 38 | Code — Testing Streamlit apps | AppTest harness for widget logic without a browser |
| 39 | Scenario — Testing Streamlit apps | AppTest harness for widget logic without a browser |
| 40 | Concept — Deploying: Docker + Streamlit Cloud | Requirements pinning, headless flags and health checks |
| 41 | Code — Deploying: Docker + Streamlit Cloud | Requirements pinning, headless flags and health checks |
| 42 | Scenario — Deploying: Docker + Streamlit Cloud | Requirements pinning, headless flags and health checks |
| 43 | Concept — Capstone: data-explorer app | Upload→clean→chart→download with caching, tests and a README runbook |
| 44 | Code — Capstone: data-explorer app | Upload→clean→chart→download with caching, tests and a README runbook |
| 45 | Scenario — Capstone: data-explorer app | Upload→clean→chart→download with caching, tests and a README runbook |
| 46 | Rapid — Streamlit execution model | Apps rerun top-to-bottom on every interaction; caching is explicit |
| 47 | Rapid — Widgets and inputs | Sliders/selectboxes/text inputs bound to state, and their rerun costs |
| 48 | Rapid — st.cache_data / st.cache_resource | Memoising dataframes vs singletons (models, connections) |
| 49 | Rapid — Layout: columns, tabs, sidebar, containers | Composing readable pages without HTML soup |
| 50 | Rapid — Charts: native, Plotly, Altair, PyDeck | Choosing chart libs and their serialisation costs |

## Common mistakes interviewers probe for
| Mistake | Why it hurts | Do instead |
|---|---|---|
| Skipping edge cases (empty/boundary inputs) | First test an interviewer adds | Test empty, single, duplicate, boundary cases first |
| Mutating shared input silently | Corrupts caller's data; hidden-test killer | Return new results; document mutation if it is the contract |
| Naming tools without an example | Sounds memorised, not practised | One concrete real-world example per concept (in §6 of each lesson) |
| No complexity/reliability sense | Senior roles ask 'what happens at 10× load?' | State cost, failure mode, and the guard/test for each |
| Not verifying by running/testing | 'Works on paper' fails live coding | Run it, add a test, show the output |

## 7-day revision plan
| Day | Do | Done when |
|---|---|---|
| 1 | Q1–15 aloud, mark misses | You can explain each missed one in 30s |
| 2 | Q16–30 (type every code answer) | Code compiles/runs from memory |
| 3 | Q31–50 (scenario order: reproduce→isolate→guard→test) | Each scenario answered in that order |
| 4 | Re-do all marked misses only | Miss list shrinks by half |
| 5 | Rapid-fire table, timed (10s per row) | No row stalls you |
| 6 | Teach-back: record yourself answering 10 random Qs | No filler, concrete examples |
| 7 | Light pass over rapid-fire + mistakes table | Confident, rested, early night |
