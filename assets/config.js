/* =====================================================================
   AGULHAS HOUSE — SITE CONFIG
   Everything you need to change before going live lives in this block.
   ===================================================================== */
window.AH_CONFIG = {
  // --- Payments -------------------------------------------------------
  // false = every "Book & pay" button becomes "Opening soon — register
  // interest" and opens WhatsApp. Switch to true only after approval.
  PAYMENTS_ENABLED: false,

  // true = send buyers to PayFast's SANDBOX (no real money).
  // Set to false (and fill in the live merchant details) for real payments.
  PAYFAST_SANDBOX: true,

  // Live PayFast credentials (from PayFast dashboard → Settings → Integration).
  PAYFAST_MERCHANT_ID: "[PAYFAST_MERCHANT_ID]",
  PAYFAST_MERCHANT_KEY: "[PAYFAST_MERCHANT_KEY]",

  // PayFast's public sandbox test merchant (published in PayFast's docs).
  // Only used while PAYFAST_SANDBOX is true.
  PAYFAST_SANDBOX_MERCHANT_ID: "10000100",
  PAYFAST_SANDBOX_MERCHANT_KEY: "46f0cd694581a",

  // TODO(signature): If you set a PASSPHRASE in your PayFast account, every
  // payment must carry an MD5 "signature" that includes that passphrase.
  // NEVER put the passphrase in this file — this site is public. The
  // signature must be generated server-side (e.g. a small Cloudflare Worker
  // that receives the form fields, appends the passphrase, returns the
  // signature). Until that exists, leave the passphrase OFF in PayFast.
  PAYFAST_SIGNATURE_ENDPOINT: "",

  // TODO(ITN): PayFast "Instant Transaction Notification" — PayFast POSTs
  // payment confirmations here. Needs a server (e.g. Cloudflare Worker)
  // that validates the ITN and emails/WhatsApps you. Leave "" to omit.
  PAYFAST_NOTIFY_URL: "",

  // Public site address, used for PayFast return/cancel links.
  // Leave "" to use whatever address the page is served from.
  SITE_URL: "", // e.g. "https://agulhas-house.co.za" (blank = current address)

  // --- Contact --------------------------------------------------------
  // International format, digits only, no + or spaces (e.g. 27821234567)
  WHATSAPP_NUMBER: "27615376460",
  EMAIL: "hello@agulhas-house.co.za",

  // --- Packages -------------------------------------------------------
  PACKAGES: {
    launch:  { item_name: "Dojo Portrait – Launch 12 Dec", amount: "1800.00", fixedDate: "2026-12-12", people: true, expires: "2026-12-12" },
    portrait:{ item_name: "Dojo Portrait",                 amount: "2500.00", people: true },
    warrior: { item_name: "Cape Town Warrior",             amount: "6500.00", people: true }
  }
};
