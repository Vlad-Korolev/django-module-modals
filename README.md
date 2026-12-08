# modals — модальные окна Bootstrap


> Самостоятельный пакет и отдельный git-репозиторий. Остальные модули не нужны.

Декларативные модальные окна Bootstrap 5: конфигурация в Python, единый
рендер `{% modals %}` в `base.html`, загрузка содержимого по HTMX, спиннер,
кнопки действий в шапке и сброс тела после закрытия.

Модуль не знает о моделях и домене: окно описывается `ModalConfig`, действия —
`ModalAction` или фабриками `action_*`.

## Возможности

- Режимы `htmx` (контент грузится кнопкой), `static` (шаблон + контекст) и
  `empty` (контент придёт через OOB).
- Размеры, scrollable/centered, backdrop, keyboard, fullscreen.
- Dropdown действий в шапке: ссылка, HTMX-запрос, копирование, закрытие.
- Права на действие через `user.has_perm()`.
- Автоматический сброс тела на спиннер после закрытия.
- Один тег `{% modals %}` собирает окна страницы и глобальные окна проекта.

## Состав

```text
django_modules/modals/
├── config.py             # ModalConfig, ModalAction
├── actions.py            # action_refresh/edit/delete/copy/open/history/close
├── mixins.py             # ModalMixin
├── templatetags/modals_tags.py
├── templates/modals/
│   ├── components/{container,actions,list,loader}.html
│   └── blocks/action.html
└── static/modals/js/reset.js
```

## Установка

```bash
# только этот модуль, без остальных
pip install -e "D:\Vlad\Projects\Python\django-modules\modals"
```

Или из git:

```bash
pip install "django-module-modals @ git+https://github.com/Vlad-Korolev/django-module-modals.git@v1.0.0"
```

```python
INSTALLED_APPS += ["django_modules.modals"]
```

В `base.html` в конце `<body>`:

```django
{% load modals_tags %}
{% modals %}

<script src="{% static 'modals/js/reset.js' %}" defer></script>
```

Тег `{% modals %}` обязателен: все окна рендерятся один раз, своей вёрстки
`modal fade` в приложениях быть не должно.

По умолчанию тег берёт окна из контекста `modals`. Глобальные окна проекта
добавляются настройкой:

```python
DM_MODALS_CONTEXT_KEYS = ("global_modals", "guide_modals", "modals")
```

## Использование

```python
from django.views.generic import DetailView
from django_modules.modals import ModalMixin, action_delete, action_refresh

class PrefixDetailView(ModalMixin, DetailView):
    model = Prefix
    template_name = "ipam/prefix_detail.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        self.add_modal(
            id="prefixInfo",
            title="Подсеть",
            icon="bi-diagram-3",
            size="modal-lg",
            actions=[
                action_refresh(self.object.get_absolute_url()),
                action_delete(
                    reverse("ipam:prefix_delete", args=[self.object.pk]),
                    confirm="Удалить подсеть?",
                    permission="ipam.delete_prefix",
                ),
            ],
        )
        return context
```

Открывающая кнопка в шаблоне:

```django
<button type="button" class="btn btn-sm btn-light"
        data-bs-toggle="modal" data-bs-target="#prefixInfo"
        hx-get="{% url 'ipam:prefix_info_modal' object.pk %}"
        hx-target="#prefixInfo-content"
        hx-swap="innerHTML">
  <i class="bi bi-info-circle"></i>
</button>
```

HTMX подгружает **только тело** в `#<id>-content`. Шапка и футер остаются
контейнера, если форма не присылает их OOB-заменой.

## API

### `ModalConfig`

```python
ModalConfig(
    id="prefixInfo",              # обязателен
    mode="htmx",                  # htmx | static | empty
    static_template="",           # обязателен для static
    static_context={},
    size="modal-lg",              # modal-sm/md/lg/xl
    scrollable=False,
    centered=False,
    backdrop="true",              # true | false | static
    keyboard=True,
    fullscreen="",                # sm-down, md-down, lg-down, xl-down, xxl-down
    icon="", title="",
    show_close=True,
    footer_template="", footer_context={},
    actions=[],                   # list[ModalAction]
    show_spinner=True,
    on_hidden_reset=True,
)
```

Свойства: `content_id` (`<id>-content`), `header_id` (`<id>-header`),
`footer_id` (`<id>-footer`), `as_dict()`.

### `ModalAction`

| Поле | Назначение |
|---|---|
| `icon`, `title` | Обязательные |
| `label` | Текст кнопки (иначе только иконка) |
| `dismiss` | Закрыть модалку |
| `url` | Обычная ссылка |
| `hx_get`, `hx_target`, `hx_swap` | HTMX-запрос |
| `copy_text` | Копирование в буфер (глобальный `copy.js` проекта) |
| `on_click` | Inline-обработчик (устаревшая опция, для совместимости) |
| `open_new_tab` | `target="_blank"` |
| `confirm` | `hx-confirm` |
| `css_class` | Доп. классы |
| `permission` | Право `rules`/Django для показа |

Фабрики: `action_refresh`, `action_edit`, `action_delete`, `action_copy`,
`action_open`, `action_history`, `action_close`.

### `ModalMixin`

- `add_modal(**kwargs) -> ModalConfig` — создаёт и регистрирует окно;
- `get_context_data()` — добавляет `modals` (список словарей).

Требует `TemplateView`-совместимый `super().get_context_data()`.

## Шаблоны

| Шаблон | Назначение |
|---|---|
| `modals/components/list.html` | Цикл по `modals` (используется тегом) |
| `modals/components/container.html` | Каркас окна: header/body/footer |
| `modals/components/actions.html` | Dropdown действий |
| `modals/components/loader.html` | Спиннер |
| `modals/blocks/action.html` | Один пункт меню |

## Права

- `ModalAction.permission` проверяется фильтром `has_perm` из `modals_tags`:
  пусто — видно всем; иначе `user.has_perm(...)`.
- Если используется `django-rules`, право должно быть зарегистрировано в
  его реестре; `has_perm` делегирует backend'ам Django.

## Требования

- Django ≥ 4.2, Bootstrap 5.3, Bootstrap Icons;
- HTMX 1.9+ — для `mode="htmx"`;
- `copy.js` проекта — только для `copy_text`.

## Тесты

```bash
pytest tests/test_modals.py
```

## Миграция из `apps.extensions`

Импорты: `apps.extensions.modals...` → `django_modules.modals...`.

Старые пути шаблонов:

| Было | Стало |
|---|---|
| `modals/pages/modals.html` | не нужен: используйте тег `{% modals %}` |
| `modals/container.html` | `modals/components/container.html` |

В `base.html` добавьте `modals/js/reset.js`; старый inline-сброс из
`container.html` больше не используется.

## Ограничения

- Один `id` — одно окно на странице.
- `mode="htmx"` не загружает контент сам: кнопка-открывашка обязана иметь
  `hx-get` и `hx-target="#<id>-content"`.
- `footer_template` нужен только для статических окон; для форм футер
  приходит OOB-заменой.
