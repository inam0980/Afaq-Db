// Fills the box under a form's customer field with that customer's saved details (VAT, CR, address...).
(function () {
  "use strict";
  const box = document.querySelector("[data-customer-details]");
  const select = document.querySelector("select[name=customer]");
  if (!box || !select) return;
  const all = JSON.parse(document.getElementById("customer-details").textContent);

  function show() {
    box.replaceChildren();
    for (const [label, value] of all[select.value] || []) {
      const dt = document.createElement("dt"), dd = document.createElement("dd"), text = document.createElement("bdi");
      dt.textContent = label;
      text.textContent = value;
      dd.append(text);
      box.append(dt, dd);
    }
    box.hidden = !box.children.length;
  }
  select.addEventListener("change", show);
  show();
})();
