"""Widgets and inputs
Sliders/selectboxes/text inputs bound to state, and their rerun costs.
Run: python3 code.py"""

def demo_widgets_and_inputs(items=(3, 1, 2)):
    '''Core operation for: Widgets and inputs. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_widgets_and_inputs())
