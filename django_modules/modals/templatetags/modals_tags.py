# django_modules/modals/templatetags/modals_tags.py
"""Шаблонные теги и фильтры расширения modals."""

from django import template
from django.conf import settings
from django.template.loader import render_to_string

register = template.Library()


@register.filter
def has_perm(user, perm):
    """
    Проверяет право пользователя.

    Если ``perm`` пусто — возвращает ``True`` (кнопка видна всегда).
    Иначе — ``user.has_perm(perm)``.

    Использование::

        {% if request.user|has_perm:action.permission %}...{% endif %}
    """
    if not perm:
        return True
    if not user or not user.is_authenticated:
        return False
    return user.has_perm(perm)


@register.simple_tag(takes_context=True)
def modals(context):
    """
    Рендерит все модальные окна страницы.

    Источник — ключи контекста из настройки ``DM_MODALS_CONTEXT_KEYS``
    (по умолчанию ``("modals",)``). Проект может добавить глобальные окна::

        DM_MODALS_CONTEXT_KEYS = ("global_modals", "guide_modals", "modals")

    Использование (в ``base.html`` в конце ``body``)::

        {% modals %}
    """
    keys = getattr(settings, "DM_MODALS_CONTEXT_KEYS", ("modals",))
    modal_list = []
    for key in keys:
        modal_list.extend(context.get(key) or [])

    if not modal_list:
        return ""

    data = context.flatten()
    data["modals"] = modal_list
    return render_to_string("modals/components/list.html", data)
