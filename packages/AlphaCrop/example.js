'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Uint8Array([0, 0, 0, 0, 0, 0, 0, 255]), 2, 1);
assert.ok(result instanceof BigUint64Array);
assert.deepEqual(Array.from(result), [1n, 0n, 2n, 1n]);
