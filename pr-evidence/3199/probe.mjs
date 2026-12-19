// Before/after probe for feed#3199.
// canonicalDeviceUserCode copied verbatim from packages/ui/src/lib/hosts.ts @ f265b8c.
// Old behaviour: trim + uppercase, exact match against stored user_code (develop).
const canonicalDeviceUserCode = (raw) => {
  const compact = raw.trim().toUpperCase().replace(/[-\s]+/g, "");
  return /^[A-HJ-NP-Z2-9]{8}$/.test(compact) ? `${compact.slice(0, 4)}-${compact.slice(4)}` : compact;
};
const oldNormalize = (raw) => raw.trim().toUpperCase();
const stored = "ABCD-EFGH"; // pending device code issued by randomDeviceUserCode
const typed = "ABCDEFGH"; // user types the same code without the hyphen at /link
const beforeQuery = oldNormalize(typed);
const afterQuery = canonicalDeviceUserCode(typed);
const out = {
  stored,
  typed,
  before: { query: beforeQuery, lookupHit: beforeQuery === stored, screen: beforeQuery === stored ? "approval form" : "Pairing code not found or expired." },
  after: { query: afterQuery, lookupHit: afterQuery === stored, screen: afterQuery === stored ? "approval form (Code ABCD-EFGH)" : "Pairing code not found or expired." },
  controls: ["ABCD-EFGH", "abcd efgh", "WXYZ-9999", ""].map((t) => ({
    typed: t,
    beforeHit: oldNormalize(t) === stored,
    afterHit: canonicalDeviceUserCode(t) === stored,
  })),
};
console.log(JSON.stringify(out, null, 2));
