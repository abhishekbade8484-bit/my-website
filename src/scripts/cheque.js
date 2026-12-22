const D = 864e5, p = (s) => (s ? new Date(s + 'T00:00Z') : null), add = (d, n) => new Date(+d + n * D);
export function addMonth(d) { const y = d.getUTCFullYear(), m = d.getUTCMonth() + 1; return new Date(Date.UTC(y, m, Math.min(d.getUTCDate(), new Date(Date.UTC(y, m + 1, 0)).getUTCDate()))); }
// Notice: 30 days from the bank's information. Payment: 15 days from receipt. Complaint: one month from the
// day after the payment period ends, that day itself being excluded (Saketh India, 1999; Econ Antri, 2013).
export function chequeDates(memo, received) {
  const a = p(memo), b = p(received);
  if (a && b && b < a) return { error: 'The notice cannot have been received before the bank returned the cheque. Please check the two dates.' };
  return { notice: a && add(a, 30), pay: b && add(b, 15), file: b && addMonth(add(b, 16)) };
}
