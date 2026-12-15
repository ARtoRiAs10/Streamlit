"""Secrets and config
st.secrets/.env handling — never hard-code keys.
Run: python3 code.py"""

def demo_secrets_and_config(items=(3, 1, 2)):
    '''Core operation for: Secrets and config. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_secrets_and_config())
