"""
Shared, application-specific exceptions.

Every business module should raise subclasses of ProcureAIError rather than
generic Exceptions, so a future global exception handler (added when the
first module needs it) can turn them into consistent JSON error responses.
"""


class ProcureAIError(Exception):
    """Base class for all application-specific errors."""
