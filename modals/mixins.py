"""
Миксин для добавления модальных окон в контекст представления.
"""

from .config import ModalConfig


class ModalMixin:
    """
    Миксин для удобного создания модальных окон в View.

    Использование::

        class MyView(ModalMixin, TemplateView):
            def get_context_data(self, **kwargs):
                context = super().get_context_data(**kwargs)
                self.add_modal(id="infoModal", title="Информация")
                self.add_modal(id="deleteModal", title="Удаление", size="modal-md", backdrop="static")
                return context

    В шаблоне::

        {% modals %}

    или, если нужен ручной цикл::

        {% for modal in modals %}
            {% include "modals/components/container.html" with modal=modal %}
        {% endfor %}
    """

    def add_modal(self, **kwargs) -> ModalConfig:
        """
        Создаёт и регистрирует модальное окно.

        Принимает те же аргументы, что и ModalConfig.
        Возвращает созданный экземпляр для возможной донастройки.
        """
        modal = ModalConfig(**kwargs)
        if not hasattr(self, "_modals"):
            self._modals = []
        self._modals.append(modal)
        return modal

    def get_context_data(self, **kwargs):
        """Добавляет список модалок в контекст."""
        context = super().get_context_data(**kwargs)
        context["modals"] = [m.as_dict() for m in getattr(self, "_modals", [])]
        return context
