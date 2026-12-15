import { createHmac, timingSafeEqual } from 'node:crypto';

function safeEqual(a, b) {
  const x = Buffer.from(a);
  const y = Buffer.from(b);
  return x.length === y.length && timingSafeEqual(x, y);
}

// Return true if a Mux webhook is genuine and recent.
// rawBody is the request body exactly as received, as a Buffer or string.
// signatureHeader is the Mux-Signature header: t=<timestamp>,v1=<hex>.
export function verifyMux(rawBody, signatureHeader, secret, { tolerance = 300, now = Date.now() / 1000 } = {}) {
  const timestamps = [];
  const signatures = [];
  for (const item of signatureHeader.split(',')) {
    const [key, ...rest] = item.trim().split('=');
    if (key === 't') timestamps.push(rest.join('='));
    if (key === 'v1') signatures.push(rest.join('='));
  }
  if (timestamps.length !== 1 || !/^\d+$/.test(timestamps[0]) || signatures.length === 0) return false;

  const expected = createHmac('sha256', secret)
    .update(`${timestamps[0]}.`)
    .update(rawBody)
    .digest('hex');
  if (!signatures.some((sig) => safeEqual(expected, sig))) return false;

  return now - Number(timestamps[0]) <= tolerance;
}

// Return true if a Twitch EventSub webhook is genuine and recent.
// headers is an object of request headers. Names are matched without regard to case.
export function verifyTwitch(headers, rawBody, secret, { maxAge = 600, now = Date.now() } = {}) {
  const h = Object.fromEntries(Object.entries(headers).map(([k, v]) => [k.toLowerCase(), v]));
  const id = h['twitch-eventsub-message-id'];
  const timestamp = h['twitch-eventsub-message-timestamp'];
  const signature = h['twitch-eventsub-message-signature'];
  if (!id || !timestamp || !signature) return false;

  // Sign the header values exactly as sent. Don't parse and reformat the timestamp.
  const expected = 'sha256=' + createHmac('sha256', secret)
    .update(id + timestamp)
    .update(rawBody)
    .digest('hex');
  if (!safeEqual(expected, signature)) return false;

  return (now - Date.parse(timestamp)) / 1000 <= maxAge;
}
