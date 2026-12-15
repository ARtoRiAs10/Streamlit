"""Testing Streamlit apps
AppTest harness for widget logic without a browser.
Run: python3 code.py"""

def demo_testing_streamlit_apps(items=(3, 1, 2)):
    '''Core operation for: Testing Streamlit apps. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_testing_streamlit_apps())
