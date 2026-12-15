"""Capstone: data-explorer app
Upload→clean→chart→download with caching, tests and a README runbook.
Run: python3 code.py"""

def demo_capstone_data_explorer_app(items=(3, 1, 2)):
    '''Core operation for: Capstone: data-explorer app. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_capstone_data_explorer_app())
