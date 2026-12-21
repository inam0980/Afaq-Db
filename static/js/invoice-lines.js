// Invoice form: add and delete lines, and show the totals while typing.
// Amounts are whole halalas (BigInt) rounded half-up, exactly as core.money does on the server.
(function () {
  "use strict";

  function hundredths(text) {                       // "12.5" -> 1250n; blank or not a number -> 0n
    const m = /^(\d*)(?:\.(\d*))?$/.exec(String(text == null ? "" : text).trim());
    return m ? BigInt((m[1] || "0") + (m[2] || "").slice(0, 2).padEnd(2, "0")) : 0n;
  }

  function lineTotals(quantity, price, discount, rate) {
    const gross = (hundredths(quantity) * hundredths(price) + 50n) / 100n;
    const off = hundredths(discount);
    const net = off > gross ? 0n : gross - off;     // the server refuses a discount above the amount
    const vat = (net * hundredths(rate) + 5000n) / 10000n;
    return { gross: Number(gross), discount: Number(off), net: Number(net), vat: Number(vat), total: Number(net + vat) };
  }

  if (typeof module !== "undefined") { module.exports = { lineTotals: lineTotals }; return; }

  const body = document.querySelector("[data-lines]");
  if (!body) return;
  const form = body.closest("form");
  const count = form.querySelector("[name=lines-TOTAL_FORMS]");
  const template = form.querySelector("[data-line-template]");
  const field = (row, name) => row.querySelector("[name$='-" + name + "']");
  const isDeleted = (row) => field(row, "DELETE").checked;
  const show = (halalas) => (halalas / 100).toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });

  function refresh() {
    const sums = { gross: 0, discount: 0, net: 0, vat: 0, total: 0 };
    for (const row of body.querySelectorAll("[data-line]")) {
      row.hidden = isDeleted(row);
      if (row.hidden) continue;
      const t = lineTotals(...["quantity", "unit_price", "discount", "vat_rate"].map((n) => field(row, n).value));
      row.querySelector("[data-line-net]").textContent = show(t.net);
      row.querySelector("[data-line-total]").textContent = show(t.total);
      for (const key in sums) sums[key] += t[key];
    }
    for (const key in sums) form.querySelector("[data-sum=" + key + "]").textContent = show(sums[key]);
  }

  function addLine() {
    const holder = document.createElement("tbody");
    holder.innerHTML = template.innerHTML.replaceAll("__prefix__", count.value);
    const row = holder.querySelector("[data-line]");
    body.append(row);
    count.value = Number(count.value) + 1;
    refresh();
    field(row, "description").focus();
  }

  form.querySelector("[data-add-line]").addEventListener("click", addLine);
  body.addEventListener("click", function (event) {
    const button = event.target.closest("[data-remove-line]");
    if (!button) return;
    field(button.closest("[data-line]"), "DELETE").checked = true;     // the server skips or deletes it on save
    refresh();
    if (!body.querySelector("[data-line]:not([hidden])")) addLine();
  });
  body.addEventListener("input", refresh);
  refresh();
})();
