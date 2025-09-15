# app/api/dependencies.py

from fastapi import Depends

def rate_limit():
    """Dummy rate limit dependency"""
    return None
