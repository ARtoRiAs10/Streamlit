"""st.cache_data / st.cache_resource
Memoising dataframes vs singletons (models, connections).
Run: python3 code.py"""

def demo_st_cache_data_st_cache_resource(items=(3, 1, 2)):
    '''Core operation for: st.cache_data / st.cache_resource. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_st_cache_data_st_cache_resource())
