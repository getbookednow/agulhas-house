/* PayIn3: reusable "Book now, pay in 3" block.
   Usage: <div data-payin3 data-price="42000" data-rate="0.225" data-trip="Cape of Two Oceans"></div>
   Display only. No payment gateway; PAYMENTS_ENABLED stays false. */
(function () {
  var STEPS = [
    { pct: 15, due: "to book your place" },
    { pct: 40, due: "90 days before arrival" },
    { pct: 45, due: "45 days before arrival" }
  ];
  function r10(n) { return Math.round(n / 10) * 10; }
  function s50(n) { return Math.round(n / 50) * 50; }
  function fmt(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ","); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  function calc(price, rate) {
    var rows = STEPS.map(function (s) {
      var zar = r10(price * s.pct / 100);
      return { pct: s.pct, due: s.due, zar: zar, sar: s50(zar * rate) };
    });
    var tz = 0, ts = 0;
    rows.forEach(function (r) { tz += r.zar; ts += r.sar; });
    return { rows: rows, zar: tz, sar: ts };
  }

  function render(el) {
    var price = Number(el.getAttribute("data-price")) || 42000;
    var rate = Number(el.getAttribute("data-rate")) || 0.225;
    var trip = el.getAttribute("data-trip") || "Cape of Two Oceans";
    var c = calc(price, rate);
    var msg = "Hi Agulhas House, I'd like to reserve a place on " + trip;
    var cards = c.rows.map(function (r, i) {
      return '<li class="p3-card"><span class="p3-step">' + (i + 1) + '</span>' +
        '<span class="p3-pct">' + r.pct + '%</span>' +
        '<span class="p3-zar">R' + fmt(r.zar) + '</span>' +
        '<span class="p3-sar">about SAR ' + fmt(r.sar) + '</span>' +
        '<span class="p3-due">' + esc(r.due) + '</span></li>';
    }).join("");
    el.innerHTML =
      '<h3 class="p3-title">Book now, pay in 3</h3>' +
      '<p class="p3-sub">Hold your family\'s place with 15% today. Pay the rest in two steps before you travel. No interest, no fees.</p>' +
      '<ol class="p3-cards">' + cards + '</ol>' +
      '<p class="p3-total">Total R' + fmt(c.zar) + ' (about SAR ' + fmt(c.sar) + ')</p>' +
      '<div class="p3-notes">' +
      '<p>Booking less than 90 days before arrival? Payments 1 and 2 are due together. Less than 45 days? Pay in full to book.</p>' +
      '<p>We send you an invoice for each payment. Pay by bank transfer (EFT or international SWIFT) to Agulhas House (Pty) Ltd.</p>' +
      '<p>SAR amounts are approximate. You pay in South African rand; the exchange rate on the day of payment applies.</p>' +
      '<p>Cancellation terms apply — see our <a href="#">Terms</a>.</p></div>' +
      '<a class="btn gold" href="https://wa.me/27615376460?text=' + encodeURIComponent(msg) + '">Reserve your place</a>';
  }
  window.PayIn3 = { calc: calc, render: render };
  var els = document.querySelectorAll("[data-payin3]");
  for (var i = 0; i < els.length; i++) render(els[i]);
})();
