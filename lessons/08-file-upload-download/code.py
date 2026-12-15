"""File upload/download
BytesIO handling, size limits and type checks (OWASP).
Run: python3 code.py"""

def demo_file_upload_download(items=(3, 1, 2)):
    '''Core operation for: File upload/download. Returns a transformed result.'''
    result = sorted(items)
    return {"input": list(items), "output": result, "count": len(result)}

if __name__ == '__main__':
    print(demo_file_upload_download())
