"""Multipage apps
pages/ routing and shared cached loaders.
Run: python3 code.py"""

def demo_multipage_apps(items=(3, 1, 2)):
    '''Core operation for: Multipage apps. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_multipage_apps())
