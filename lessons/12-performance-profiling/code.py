"""Performance profiling
Callback costs, fragment reruns (@st.fragment) and measured wins.
Run: python3 code.py"""

def demo_performance_profiling(items=(3, 1, 2)):
    '''Core operation for: Performance profiling. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_performance_profiling())
