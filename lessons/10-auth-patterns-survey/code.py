"""Auth patterns (survey)
OIDC/query-param approaches and their limits.
Run: python3 code.py"""

def demo_auth_patterns_survey(items=(3, 1, 2)):
    '''Core operation for: Auth patterns (survey). Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_auth_patterns_survey())
