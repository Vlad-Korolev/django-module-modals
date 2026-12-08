// django_modules/modals/static/modals/js/reset.js
// Сброс содержимого HTMX-модалки на спиннер после закрытия.

(function () {
    'use strict';

    document.addEventListener('hidden.bs.modal', function (event) {
        var modal = event.target;
        if (!modal || !modal.matches('[data-modal-reset]')) {
            return;
        }

        var content = document.getElementById(modal.getAttribute('data-modal-content'));
        var template = document.getElementById(modal.getAttribute('data-modal-loader'));
        if (content && template) {
            content.innerHTML = template.innerHTML;
        }
    });
})();
