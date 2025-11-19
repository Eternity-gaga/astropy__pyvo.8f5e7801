# Licensed under a 3-clause BSD style license - see LICENSE.rst

from astropy.utils.exceptions import AstropyWarning

__all__ = ['XMLWarning', 'UnknownElementWarning']


def _format_message(message, name, config=None, pos=None):
    if config is None:
        config = {}
    if pos is None:
        pos = ('?', '?')
    filename = config.get('filename', '?')

    return '{}:{}:{}: {}: {}'.format(filename, pos[0], pos[1], name, message)


class XMLWarning(AstropyWarning):
    """
    Base warning for violations of XML specifications
    """

    def __init__(self, args, config=None, pos=None):
        """TODO: Implement this function"""
        message_template = getattr(self, 'message_template', '{}')
        default_args = getattr(self, 'default_args', ())
        
        if not isinstance(args, (list, tuple)):
            args = [args]
        
        args = args or default_args
        message = message_template.format(*args)
        
        formatted_message = _format_message(
            message, self.__class__.__name__, config, pos)
        
        super().__init__(formatted_message)


class UnknownElementWarning(XMLWarning):
    """
    Warning for missing xml elements
    """
    message_template = "Unknown element {}"
    default_args = ('x',)
