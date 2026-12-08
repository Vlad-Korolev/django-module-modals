"""Тесты расширения modals: конфиг, миксин, тег и права."""

import pytest
from django.template import Context, Template
from django.template.loader import render_to_string
from django.test import RequestFactory, override_settings
from django.views.generic import TemplateView

from django_modules.modals import (
    ModalAction,
    ModalConfig,
    ModalMixin,
    action_close,
    action_delete,
    action_refresh,
)


def test_modal_config_computes_ids():
    modal = ModalConfig(id="info", title="Информация")
    data = modal.as_dict()

    assert modal.content_id == "info-content"
    assert modal.header_id == "info-header"
    assert modal.footer_id == "info-footer"
    assert data["content_id"] == "info-content"
    assert data["mode"] == "htmx"


def test_modal_config_validates_mode_and_static_template():
    with pytest.raises(ValueError, match="mode"):
        ModalConfig(id="bad", mode="iframe")

    with pytest.raises(ValueError, match="static_template"):
        ModalConfig(id="bad", mode="static")


def test_modal_action_factories():
    assert action_refresh("/refresh/").hx_get == "/refresh/"
    assert action_delete("/delete/", confirm="Точно?").confirm == "Точно?"
    assert action_close().dismiss is True

    custom = ModalAction(icon="bi-x", title="X", permission="app.change_item")
    assert custom.permission == "app.change_item"


def test_modal_mixin_collects_modals():
    class DemoView(ModalMixin, TemplateView):
        pass

    view = DemoView()
    view.request = RequestFactory().get("/")
    view.add_modal(id="first", title="Первый")
    view.add_modal(id="second", title="Второй", size="modal-sm")

    context = view.get_context_data()
    assert [m["id"] for m in context["modals"]] == ["first", "second"]
    assert context["modals"][1]["size"] == "modal-sm"


def test_modals_tag_renders_all_from_context():
    first = ModalConfig(id="first", title="Первый", show_spinner=False)
    second = ModalConfig(id="second", title="Второй", show_spinner=False)

    html = Template("{% load modals_tags %}{% modals %}").render(
        Context({"modals": [first.as_dict(), second.as_dict()]})
    )

    assert 'id="first"' in html
    assert 'id="second"' in html
    assert "Первый" in html
    assert "Второй" in html


@override_settings(DM_MODALS_CONTEXT_KEYS=("global_modals", "modals"))
def test_modals_tag_supports_extra_context_keys():
    global_modal = ModalConfig(id="global", title="Глобальная", show_spinner=False)
    page_modal = ModalConfig(id="page", title="Страница", show_spinner=False)

    html = Template("{% load modals_tags %}{% modals %}").render(
        Context(
            {
                "global_modals": [global_modal.as_dict()],
                "modals": [page_modal.as_dict()],
            }
        )
    )

    assert 'id="global"' in html
    assert 'id="page"' in html


def test_modals_tag_returns_empty_without_modals():
    html = Template("{% load modals_tags %}{% modals %}").render(Context({}))
    assert html.strip() == ""


def test_has_perm_filter(user, anonymous_request):
    template = Template(
        "{% load modals_tags %}"
        "{% if request.user|has_perm:perm %}yes{% else %}no{% endif %}"
    )

    assert template.render(Context({"request": anonymous_request, "perm": ""})) == "yes"
    assert (
        template.render(
            Context({"request": anonymous_request, "perm": "auth.view_group"})
        )
        == "no"
    )

    request = RequestFactory().get("/")
    request.user = user
    assert (
        template.render(Context({"request": request, "perm": "auth.view_group"})) == "no"
    )


def test_modal_container_renders_actions_and_loader():
    modal = ModalConfig(
        id="edit",
        title="Редактирование",
        actions=[action_refresh("/refresh/")],
    )
    html = render_to_string(
        "modals/components/container.html", {"modal": modal.as_dict()}
    )

    assert 'id="edit"' in html
    assert 'id="edit-content"' in html
    assert "modal-dialog modal-lg" in html
    assert 'hx-get="/refresh/"' in html
    assert 'data-modal-reset="1"' in html


def test_modal_action_on_click_is_legacy_compatible():
    modal = ModalConfig(
        id="legacy",
        title="Legacy",
        show_spinner=False,
        actions=[ModalAction(icon="bi-x", title="Custom", on_click="alert(1)")],
    )
    html = render_to_string(
        "modals/components/container.html", {"modal": modal.as_dict()}
    )

    assert 'onclick="alert(1)"' in html
    assert "Custom" in html
