"""Charts: native, Plotly, Altair, PyDeck
Choosing chart libs and their serialisation costs.
Run: python3 code.py"""

def demo_charts_native_plotly_altair_pydeck(items=(3, 1, 2)):
    '''Core operation for: Charts: native, Plotly, Altair, PyDeck. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_charts_native_plotly_altair_pydeck())
