"""Deploying: Docker + Streamlit Cloud
Requirements pinning, headless flags and health checks.
Run: python3 code.py"""

def demo_deploying_docker_streamlit_cloud(items=(3, 1, 2)):
    '''Core operation for: Deploying: Docker + Streamlit Cloud. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_deploying_docker_streamlit_cloud())
