# django_modules/modals/actions.py
"""Типовые фабрики кнопок действий для модальных окон."""

from .config import ModalAction


def action_refresh(
    url: str,
    target: str = "",
    title: str = "Обновить",
    permission: str = "",
) -> ModalAction:
    """
    Кнопка «Обновить».

    Перезагружает контент модалки HTMX-запросом.

    Args:
        url: URL для перезагрузки контента.
        target: HTMX-таргет. Если пусто — рендер подставит ``#<modal_id>-content``.
        title: Подпись кнопки.
        permission: Правило ``rules`` для показа. Если пусто — кнопка видна всегда.
    """
    return ModalAction(
        icon="bi-arrow-clockwise",
        title=title,
        hx_get=url,
        hx_target=target,
        hx_swap="innerHTML",
        permission=permission,
    )


def action_edit(
    url: str,
    target: str = "",
    title: str = "Редактировать",
    permission: str = "",
) -> ModalAction:
    """
    Кнопка «Редактировать».

    Открывает форму редактирования внутри модалки.

    Args:
        url: URL формы редактирования.
        target: HTMX-таргет. Если пусто — ``#<modal_id>-content``.
        title: Подпись кнопки.
        permission: Правило ``rules`` для показа. Если пусто — кнопка видна всегда.
    """
    return ModalAction(
        icon="bi-pencil",
        title=title,
        hx_get=url,
        hx_target=target,
        hx_swap="innerHTML",
        permission=permission,
    )


def action_delete(
    url: str,
    target: str = "",
    title: str = "Удалить",
    confirm: str = "",
    permission: str = "",
) -> ModalAction:
    """
    Кнопка «Удалить».

    Открывает подтверждение удаления внутри модалки.

    Args:
        url: URL формы подтверждения.
        target: HTMX-таргет. Если пусто — ``#<modal_id>-content``.
        title: Подпись кнопки.
        confirm: Текст подтверждения (``hx-confirm``).
        permission: Правило ``rules`` для показа. Если пусто — кнопка видна всегда.
    """
    return ModalAction(
        icon="bi-trash",
        title=title,
        hx_get=url,
        hx_target=target,
        hx_swap="innerHTML",
        confirm=confirm,
        css_class="text-danger",
        permission=permission,
    )


def action_copy(
    text: str,
    title: str = "Копировать",
    permission: str = "",
) -> ModalAction:
    """
    Кнопка «Копировать».

    Копирует текст в буфер обмена через глобальный ``copy.js``.

    Args:
        text: Текст для копирования.
        title: Подпись кнопки.
        permission: Правило ``rules`` для показа. Если пусто — кнопка видна всегда.
    """
    return ModalAction(
        icon="bi-copy",
        title=title,
        copy_text=text,
        permission=permission,
    )


def action_open(
    url: str,
    title: str = "Открыть на сайте",
    permission: str = "",
) -> ModalAction:
    """
    Кнопка «Открыть на сайте».

    Открывает ссылку в новой вкладке.

    Args:
        url: URL детальной страницы объекта.
        title: Подпись кнопки.
        permission: Правило ``rules`` для показа. Если пусто — кнопка видна всегда.
    """
    return ModalAction(
        icon="bi-arrow-up-right",
        title=title,
        url=url,
        open_new_tab=True,
        permission=permission,
    )


def action_history(
    url: str,
    target: str = "",
    title: str = "История",
    permission: str = "",
) -> ModalAction:
    """
    Кнопка «История».

    Открывает историю объекта внутри модалки.

    Args:
        url: URL истории.
        target: HTMX-таргет. Если пусто — ``#<modal_id>-content``.
        title: Подпись кнопки.
        permission: Правило ``rules`` для показа. Если пусто — кнопка видна всегда.
    """
    return ModalAction(
        icon="bi-clock-history",
        title=title,
        hx_get=url,
        hx_target=target,
        hx_swap="innerHTML",
        permission=permission,
    )


def action_close(
    title: str = "Закрыть",
    permission: str = "",
) -> ModalAction:
    """
    Кнопка «Закрыть».

    Закрывает модалку (``data-bs-dismiss="modal"``).
    Обычно не нужна — крестик в шапке есть всегда.
    Используется, если нужна явная кнопка «Закрыть» в actions.

    Args:
        title: Подпись кнопки.
        permission: Правило ``rules`` для показа. Если пусто — кнопка видна всегда.
    """
    return ModalAction(
        icon="bi-x-lg",
        title=title,
        dismiss=True,
        permission=permission,
    )
