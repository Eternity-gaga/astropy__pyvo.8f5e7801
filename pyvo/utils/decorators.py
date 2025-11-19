# Licensed under a 3-clause BSD style license - see LICENSE.rst

from functools import partial, wraps


def stream_decode_content(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        """TODO: Implement this function"""
        stream = func(*args, **kwargs)
        stream.read = partial(stream.read, decode_content=True)
        return stream

    return wrapper


def response_decode_content(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        response = func(*args, **kwargs)
        response.raw.read = partial(response.raw.read, decode_content=True)
        return response

    return wrapper
