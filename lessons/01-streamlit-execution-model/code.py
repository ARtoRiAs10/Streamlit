"""Streamlit execution model
Apps rerun top-to-bottom on every interaction; caching is explicit.
Run: python3 code.py"""

def demo_streamlit_execution_model(items=(3, 1, 2)):
    '''Core operation for: Streamlit execution model. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_streamlit_execution_model())
