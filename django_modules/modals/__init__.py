# django_modules/modals/__init__.py
"""Публичный API расширения modals."""
__version__ = "1.0.1"


from .actions import (
    action_close,
    action_copy,
    action_delete,
    action_edit,
    action_history,
    action_open,
    action_refresh,
)
from .config import ModalAction, ModalConfig
from .mixins import ModalMixin

__all__ = [
    "ModalAction",
    "ModalConfig",
    "ModalMixin",
    "action_close",
    "action_copy",
    "action_delete",
    "action_edit",
    "action_history",
    "action_open",
    "action_refresh",
]
