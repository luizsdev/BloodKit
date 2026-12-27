'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Uint8Array([65, 65, 65]), new Uint8Array([65, 65]));
assert.ok(result instanceof BigUint64Array);
assert.deepEqual(Array.from(result), [0n, 1n]);
