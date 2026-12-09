(function () {
  var C = window.AH_CONFIG || {};
  var root = document.documentElement;

  /* ---------- language ---------- */
  function getLang() { return "en";
    var q = (location.search.match(/[?&]lang=(en|zh)/) || [])[1];
    if (q) return q;
    try { var s = localStorage.getItem("ah_lang"); if (s === "en" || s === "zh") return s; } catch (e) {}
    return "en";
  }
  function setLang(l) {
    root.setAttribute("data-lang", l);
    root.setAttribute("lang", l === "zh" ? "zh-CN" : "en");
    try { localStorage.setItem("ah_lang", l); } catch (e) {}
    document.querySelectorAll("[data-ph-en]").forEach(function (el) {
      el.placeholder = el.getAttribute(l === "zh" ? "data-ph-zh" : "data-ph-en");
    });
    document.querySelectorAll(".lang-toggle").forEach(function (b) {
      b.textContent = l === "zh" ? "EN" : "中文";
      b.setAttribute("aria-label", l === "zh" ? "Switch to English" : "切换到中文");
    });
  }
  setLang(getLang());
  document.addEventListener("click", function (e) {
    var t = e.target.closest(".lang-toggle");
    if (t) setLang(root.getAttribute("data-lang") === "zh" ? "en" : "zh");
  });
  function L() { return root.getAttribute("data-lang") === "zh" ? "zh" : "en"; }

  /* ---------- WhatsApp links ---------- */
  function wa(text) {
    return "https://wa.me/" + (C.WHATSAPP_NUMBER || "") + (text ? "?text=" + encodeURIComponent(text) : "");
  }
  document.querySelectorAll("[data-wa]").forEach(function (a) {
    a.href = wa(a.getAttribute("data-wa"));
    a.target = "_blank"; a.rel = "noopener";
  });

  /* ---------- launch offer expiry ---------- */
  var today = new Date(); today.setHours(0, 0, 0, 0);
  function iso(d) { return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
  var launch = C.PACKAGES && C.PACKAGES.launch;
  if (launch && iso(today) > launch.expires) {
    document.querySelectorAll("[data-launch]").forEach(function (el) { el.hidden = true; });
  }

  /* ---------- booking buttons ---------- */
  var interestText = {
    launch: "Hi, I'm interested in the Dojo Portrait launch shoot on 12 December (R1,800).",
    portrait: "Hi, I'm interested in the Dojo Portrait photoshoot.",
    warrior: "Hi, I'm interested in the Cape Town Warrior photoshoot."
  };
  document.querySelectorAll("[data-book]").forEach(function (btn) {
    var key = btn.getAttribute("data-book");
    if (!C.PAYMENTS_ENABLED) {
      btn.querySelectorAll("[data-on]").forEach(function (s) { s.hidden = true; });
      btn.querySelectorAll("[data-off]").forEach(function (s) { s.hidden = false; });
      btn.addEventListener("click", function () { window.open(wa(interestText[key]), "_blank", "noopener"); });
    } else {
      btn.addEventListener("click", function () { openBooking(key); });
    }
  });

  /* ---------- booking dialog ---------- */
  window.addEventListener("pageshow", function () { var s = document.getElementById("bk-submit"); if (s) s.disabled = false; });
  var dlg = document.getElementById("booking");
  if (!dlg) return;
  var form = document.getElementById("booking-form");
  var err = document.getElementById("bk-err");
  var current = null;
  var names = {
    launch: { en: "Dojo Portrait — Launch 12 Dec", zh: "道场肖像 — 12月12日首发场" },
    portrait: { en: "Dojo Portrait", zh: "道场肖像" },
    warrior: { en: "Cape Town Warrior", zh: "开普敦武者" }
  };
  function fmt(a) { return "R" + Number(a).toLocaleString("en-ZA", { maximumFractionDigits: 0 }).replace(/\s/g, ","); }

  function openBooking(key) {
    current = key;
    var p = C.PACKAGES[key];
    form.reset(); err.textContent = "";
    document.getElementById("bk-title-en").textContent = names[key].en;
    document.getElementById("bk-title-zh").textContent = names[key].zh;
    document.getElementById("bk-total").textContent = fmt(p.amount);
    var date = form.elements.date;
    var min = new Date(today); min.setDate(min.getDate() + 2);
    if (p.fixedDate) { date.value = p.fixedDate; date.min = date.max = p.fixedDate; date.readOnly = true; }
    else { date.readOnly = false; date.min = iso(min); date.removeAttribute("max"); }
    document.getElementById("bk-people").hidden = !p.people;
    dlg.showModal();
    form.elements.name.focus();
  }
  document.querySelectorAll("[data-close]").forEach(function (b) { b.addEventListener("click", function () { dlg.close(); }); });

  var msgs = {
    required: { en: "Please fill in every field.", zh: "请填写所有字段。" },
    email: { en: "Please enter a valid email address.", zh: "请输入有效的电子邮箱。" },
    phone: { en: "Please enter your WhatsApp number with country code.", zh: "请输入含国家代码的WhatsApp号码。" },
    terms: { en: "Please tick the box to agree to the Booking Terms and Photo Consent.", zh: "请勾选同意预订条款与肖像授权。" }
  };

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var f = form.elements, l = L();
    var name = f.name.value.trim(), email = f.email.value.trim(), phone = f.phone.value.trim();
    if (!name || !email || !phone || !f.date.value || !f.belt.value) { err.textContent = msgs.required[l]; return; }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { err.textContent = msgs.email[l]; return; }
    if (phone.replace(/\D/g, "").length < 8) { err.textContent = msgs.phone[l]; return; }
    if (!f.agree.checked) { err.textContent = msgs.terms[l]; return; }
    err.textContent = "";
    submitToPayFast({
      name: name, email: email, phone: phone, date: f.date.value,
      belt: f.belt.value, people: f.people.value || "1"
    });
  });

  function submitToPayFast(d) {
    var p = C.PACKAGES[current];
    var sandbox = !!C.PAYFAST_SANDBOX;
    var base = (C.SITE_URL || location.origin).replace(/\/$/, "");
    var parts = d.name.split(/\s+/);
    var first = parts.shift(), last = parts.join(" ") || "-";
    // PayFast field order matters if a signature is ever added.
    var fields = [
      ["merchant_id", sandbox ? C.PAYFAST_SANDBOX_MERCHANT_ID : C.PAYFAST_MERCHANT_ID],
      ["merchant_key", sandbox ? C.PAYFAST_SANDBOX_MERCHANT_KEY : C.PAYFAST_MERCHANT_KEY],
      ["return_url", base + "/thank-you/"],
      ["cancel_url", base + "/payment-cancelled/"]
    ];
    if (C.PAYFAST_NOTIFY_URL) fields.push(["notify_url", C.PAYFAST_NOTIFY_URL]);
    fields.push(
      ["name_first", first.slice(0, 100)],
      ["name_last", last.slice(0, 100)],
      ["email_address", d.email.slice(0, 100)],
      ["m_payment_id", "AH-" + Date.now().toString(36).toUpperCase()],
      ["amount", p.amount],
      ["item_name", p.item_name],
      ["item_description", ("Date " + d.date + " · " + d.belt + " · " + d.people + " pax").slice(0, 255)],
      ["custom_str1", d.phone.slice(0, 255)],
      ["custom_str2", d.date],
      ["custom_str3", d.belt.slice(0, 255)],
      ["custom_str4", String(d.people)],
      ["custom_str5", L()]
    );
    // TODO(signature): if PAYFAST_SIGNATURE_ENDPOINT is set, POST `fields`
    // there, receive {signature}, and push ["signature", sig] before submit.
    var out = document.createElement("form");
    out.method = "POST";
    out.action = sandbox ? "https://sandbox.payfast.co.za/eng/process" : "https://www.payfast.co.za/eng/process";
    fields.forEach(function (kv) {
      var i = document.createElement("input");
      i.type = "hidden"; i.name = kv[0]; i.value = kv[1];
      out.appendChild(i);
    });
    document.body.appendChild(out);
    document.getElementById("bk-submit").disabled = true;
    out.submit();
  }
})();
(function(){
  var f=document.getElementById("enquiry");
  if(f){f.addEventListener("submit",function(e){e.preventDefault();var x=f.elements;
    var body="Name: "+x.name.value+"\nGroup size: "+x.size.value+"\nPreferred dates: "+x.dates.value+"\nInterest: "+x.interest.value;
    location.href="mailto:hello@agulhas-house.co.za?subject="+encodeURIComponent("Group programme enquiry")+"&body="+encodeURIComponent(body);});}
  if(!("IntersectionObserver" in window))return;
  var els=document.querySelectorAll("main section:not(.hero) .wrap");
  var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add("in");io.unobserve(en.target);}});},{threshold:.12});
  els.forEach(function(el){el.classList.add("reveal");io.observe(el);});
})();
