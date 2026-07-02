from datetime import datetime


def build_envelope(status_code, message, data=None, error=None, path=None):
    return {
        "statusCode": status_code,
        "data": data,
        "error": error,
        "message": message,
        "timestamp": datetime.now().isoformat(),
        "path": path
    }
