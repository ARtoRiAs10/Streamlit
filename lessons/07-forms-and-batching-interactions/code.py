"""Forms and batching interactions
st.form batching so apps do not rerun per keystroke.
Run: python3 code.py"""

def demo_forms_and_batching_interactions(items=(3, 1, 2)):
    '''Core operation for: Forms and batching interactions. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_forms_and_batching_interactions())
