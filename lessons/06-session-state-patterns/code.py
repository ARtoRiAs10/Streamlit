"""Session state patterns
Initialising, guarding and namespacing session_state keys.
Run: python3 code.py"""

def demo_session_state_patterns(items=(3, 1, 2)):
    '''Core operation for: Session state patterns. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_session_state_patterns())
