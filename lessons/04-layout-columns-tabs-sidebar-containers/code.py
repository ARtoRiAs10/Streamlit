"""Layout: columns, tabs, sidebar, containers
Composing readable pages without HTML soup.
Run: python3 code.py"""

def demo_layout_columns_tabs_sidebar_containers(items=(3, 1, 2)):
    '''Core operation for: Layout: columns, tabs, sidebar, containers. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_layout_columns_tabs_sidebar_containers())
