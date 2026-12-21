// Service contract form: service, payment and visit rows, "split equally", and the payments' running total.
// The quotation form uses it for its service rows too.
// Dates follow service_contracts/periods.py and amounts are whole halalas, so the server agrees.
(function () {
  "use strict";

  function halalas(text) {
    const m = /^(\d*)(?:\.(\d*))?$/.exec(String(text == null ? "" : text).trim());
    return m ? Number((m[1] || "0") + (m[2] || "").slice(0, 2).padEnd(2, "0")) : 0;
  }
  const amountText = (h) => Math.floor(h / 100) + "." + String(h % 100).padStart(2, "0");
  const DAY = 86400000;

  function addMonths(time, months) {
    const d = new Date(time), month = d.getUTCMonth() + months;
    const last = new Date(Date.UTC(d.getUTCFullYear(), month + 1, 0)).getUTCDate();
    return Date.UTC(d.getUTCFullYear(), month, Math.min(d.getUTCDate(), last));
  }

  // Equal payments (the first ones carry the odd halalas), spread evenly over the period.
  function splitPayments(total, count, start, months) {
    const sum = halalas(total), first = Date.parse(start + "T00:00:00Z"), rows = [];
    for (let i = 0; i < count; i++) {
      const whole = Math.floor((i * months) / count), rest = (i * months) % count;
      const day = Math.min(addMonths(first, whole) + Math.floor((rest * 30) / count) * DAY, addMonths(first, whole + 1) - DAY);
      rows.push({
        amount: amountText(Math.floor(sum / count) + (i < sum % count ? 1 : 0)),
        due_date: new Date(day).toISOString().slice(0, 10),
      });
    }
    return rows;
  }

  if (typeof module !== "undefined") { module.exports = { splitPayments: splitPayments }; return; }

  const field = (row, name) => row.querySelector("[name$='-" + name + "']");

  function rowSet(box, changed) {
    const body = box.querySelector("[data-rows]");
    const count = box.querySelector("[name=" + box.dataset.formset + "-TOTAL_FORMS]");
    const rows = () => [...body.querySelectorAll("[data-row]")].filter((row) => !field(row, "DELETE").checked);
    const refresh = () => {
      for (const row of body.querySelectorAll("[data-row]")) row.hidden = field(row, "DELETE").checked;
      changed(rows());
    };
    const add = (values) => {
      const holder = document.createElement("tbody");
      holder.innerHTML = box.querySelector("template").innerHTML.replaceAll("__prefix__", count.value);
      const row = holder.querySelector("[data-row]");
      for (const name in values) field(row, name).value = values[name];
      body.append(row);
      count.value = Number(count.value) + 1;
      refresh();
    };
    const remove = (row) => { field(row, "DELETE").checked = true; refresh(); };
    box.querySelector("[data-add]").addEventListener("click", () => add({}));
    body.addEventListener("click", (event) => {
      const button = event.target.closest("[data-remove]");
      if (button) remove(button.closest("[data-row]"));
    });
    body.addEventListener("input", refresh);
    refresh();
    return { add: add, remove: remove, rows: rows, refresh: refresh };
  }

  for (const services of document.querySelectorAll("[data-formset=services]")) rowSet(services, function () {});

  const box = document.querySelector("[data-formset=payments]");
  if (!box) return;
  const form = box.closest("form");
  const sum = (name) => form.querySelector("[data-sum=" + name + "]");

  const payments = rowSet(box, function (rows) {
    const total = halalas(form.elements.total.value);
    const planned = rows.reduce((s, row) => s + halalas(field(row, "amount").value), 0);
    const left = total - planned, vat = Math.floor((total * 15 + 50) / 100);
    sum("planned").textContent = amountText(planned);
    sum("left").textContent = (left < 0 ? "-" : "") + amountText(Math.abs(left));
    sum("left").classList.toggle("text-loss", left !== 0);
    sum("vat").textContent = amountText(vat);
    sum("total").textContent = amountText(total + vat);
  });
  form.elements.total.addEventListener("input", payments.refresh);

  const split = form.querySelector("[data-split]");
  if (split) split.addEventListener("click", function () {
    const count = Math.min(Math.max(parseInt(form.querySelector("[data-split-count]").value, 10) || 1, 1), 120);
    const start = form.elements.start_date.value, months = Number(form.elements.duration_months.value);
    if (!start || !months) return form.reportValidity();
    payments.rows().forEach(payments.remove);
    splitPayments(form.elements.total.value, count, start, months).forEach(payments.add);
  });

  const visits = document.querySelector("[data-formset=visits]");
  if (visits) rowSet(visits, function (rows) { sum("visits").textContent = rows.length; });
})();
