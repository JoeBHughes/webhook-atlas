// Run every Node snippet in the docs against the signature test vectors.
// Usage: node --test tests/
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { verifyMux, verifyTwitch } from '../snippets/node/verify.mjs';

const data = JSON.parse(readFileSync(new URL('./vectors.json', import.meta.url), 'utf8'));

for (const v of data.vectors) {
  test(`${v.platform}: ${v.name}`, () => {
    const body = Buffer.from(v.body, 'utf8');
    const result = v.platform === 'mux'
      ? verifyMux(body, v.headers['Mux-Signature'] ?? '', data.secret, { now: v.now })
      : verifyTwitch(v.headers, body, data.secret, { now: v.now * 1000 });
    assert.equal(result, v.expect);
  });
}
