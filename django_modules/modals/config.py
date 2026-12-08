# django_modules/modals/config.py
"""Конфигурация модальных окон расширения modals."""

from dataclasses import dataclass, field


@dataclass
class ModalAction:
    """
    Одна кнопка действия в шапке модального окна.

    Рендерится как пункт dropdown-меню. Если action-ов нет —
    dropdown не показывается, остаётся только крестик «Закрыть».
    """

    icon: str
    """Bootstrap-иконка (например, ``bi-pencil``). Обязательный."""

    title: str
    """Подпись пункта в dropdown + tooltip. Обязательный."""

    label: str = ""
    """Текст кнопки. Если пусто — рендерится только иконка."""

    dismiss: bool = False
    """True — кнопка закрывает модалку (``data-bs-dismiss="modal"``)."""

    url: str = ""
    """URL для обычной ссылки ``<a href="...">``."""

    hx_get: str = ""
    """URL для HTMX-запроса (``hx-get``)."""

    hx_target: str = ""
    """HTMX-таргет. Если пусто — ``#{{ modal.id }}-content`` (подставляется в шаблоне)."""

    hx_swap: str = "innerHTML"
    """Способ подстановки HTMX-ответа."""

    copy_text: str = ""
    """Текст для копирования в буфер (используется глобальный ``copy.js``)."""

    on_click: str = ""
    """Inline JS-обработчик (``onclick``). Устаревшая опция для кастомных действий."""

    open_new_tab: bool = False
    """True — ссылка открывается в новой вкладке (``target="_blank"``)."""

    confirm: str = ""
    """Текст подтверждения HTMX (``hx-confirm``)."""

    css_class: str = ""
    """Дополнительные CSS-классы на кнопке (например, ``text-danger``)."""

    permission: str = ""
    """Правило ``rules`` для показа. Если пусто — кнопка видна всегда."""


@dataclass
class ModalConfig:
    """
    Конфигурация одного модального окна Bootstrap 5.3.

    Передаётся в ``ModalMixin.add_modal(**kwargs)``.
    В шаблоне рендерится через ``modals/components/container.html``.
    """

    # region Обязательные

    id: str
    """Уникальный HTML-идентификатор модалки (``infoModal``). Обязательный."""

    # endregion

    # region Режим загрузки контента

    mode: str = "htmx"
    """
    Режим загрузки body:

    - ``"htmx"`` — body пустой (спиннер), контент загружает открывающая кнопка
      через ``hx-get``;
    - ``"static"`` — body рендерится из ``static_template`` + ``static_context``;
    - ``"empty"`` — body пустой, без спиннера (контент придёт через OOB).
    """

    static_template: str = ""
    """Имя шаблона для отрисовки body (используется в ``mode="static"``)."""

    static_context: dict = field(default_factory=dict)
    """Контекст для ``static_template`` (используется в ``mode="static"``)."""

    # endregion

    # region Отображение

    size: str = "modal-lg"
    """Размер модалки: ``modal-sm``, ``modal-md``, ``modal-lg``, ``modal-xl``."""

    scrollable: bool = False
    """True — добавляет ``modal-dialog-scrollable`` (прокрутка тела)."""

    centered: bool = False
    """True — добавляет ``modal-dialog-centered`` (вертикальное центрирование)."""

    backdrop: str = "true"
    """
    Поведение фона:

    - ``"true"`` — фон + закрытие по клику;
    - ``"false"`` — без фона;
    - ``"static"`` — фон без закрытия по клику.
    """

    keyboard: bool = True
    """True — закрытие по Escape."""

    fullscreen: str = ""
    """Полноэкранный режим: ``""``, ``"sm-down"``, ``"md-down"``, ``"lg-down"``, ``"xl-down"``, ``"xxl-down"``."""

    # endregion

    # region Header (дефолт)

    icon: str = ""
    """Bootstrap-иконка (например, ``bi-pencil``)."""

    title: str = ""
    """Заголовок в шапке. Если форма шлёт свой header через OOB — будет перезаписан."""

    show_close: bool = True
    """True — показывать крестик «Закрыть» в правом верхнем углу."""

    # endregion

    # region Footer (дефолт)

    footer_template: str = ""
    """
    Имя шаблона для footer. Используется только для статических модалок
    (без формы). Для форм footer приходит через OOB.
    """

    footer_context: dict = field(default_factory=dict)
    """Контекст для ``footer_template``."""

    # endregion

    # region Кнопки действий в шапке

    actions: list[ModalAction] = field(default_factory=list)
    """
    Список кнопок действий. Рендерятся как dropdown справа в шапке.
    Если пусто — только крестик «Закрыть».
    """

    # endregion

    # region HTMX-поведение

    show_spinner: bool = True
    """True — показывать спиннер при открытии (для ``mode="htmx"``)."""

    on_hidden_reset: bool = True
    """True — при закрытии модалки сбросить body на спиннер (для ``mode="htmx"``)."""

    # endregion

    @property
    def content_id(self) -> str:
        """ID контейнера body (авто: ``f"{id}-content"``)."""
        return f"{self.id}-content"

    def __post_init__(self) -> None:
        """Проверяет режим загрузки и обязательный шаблон для static."""
        if self.mode not in {"htmx", "static", "empty"}:
            raise ValueError(
                f"ModalConfig '{self.id}': неизвестный mode '{self.mode}'. "
                "Допустимо: htmx, static, empty."
            )
        if self.mode == "static" and not self.static_template:
            raise ValueError(
                f"ModalConfig '{self.id}': mode='static' требует static_template."
            )

    @property
    def header_id(self) -> str:
        """ID контейнера header (авто: ``f"{id}-header"``)."""
        return f"{self.id}-header"

    @property
    def footer_id(self) -> str:
        """ID контейнера footer (авто: ``f"{id}-footer"``)."""
        return f"{self.id}-footer"

    def as_dict(self) -> dict:
        """
        Возвращает словарь для передачи в шаблон.

        Включает поля dataclass + вычисляемые свойства
        (``content_id``, ``header_id``, ``footer_id``).
        """
        data = {name: getattr(self, name) for name in self.__dataclass_fields__}
        data["content_id"] = self.content_id
        data["header_id"] = self.header_id
        data["footer_id"] = self.footer_id
        return data
