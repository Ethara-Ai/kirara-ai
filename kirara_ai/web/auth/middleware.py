from functools import wraps

from quart import g, jsonify, request

from kirara_ai.web.auth.services import AuthService


def require_auth(f):
    @wraps(f)
    pass
