// Quotation form: a quotation for a job or invoice asks for its service; one for a service contract
// asks for the duration and the services with their visits. contract-form.js runs the service rows.
(function () {
  "use strict";
  const kind = document.querySelector("[name=kind]");
  if (!kind) return;

  function show() {
    for (const part of document.querySelectorAll("[data-kind]")) part.hidden = part.dataset.kind !== kind.value;
    const box = document.querySelector("[data-formset=services]");
    if (kind.value === "contract" && box && !box.querySelector("[data-row]:not([hidden])")) {
      box.querySelector("[data-add]").click();                       // start with one service row
    }
  }

  kind.addEventListener("change", show);
  show();
})();
