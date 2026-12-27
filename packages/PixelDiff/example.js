'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Uint8Array([0, 0, 0, 0]), new Uint8Array([1, 1, 1, 1]), 1, 1);
assert.ok(result instanceof BigUint64Array);
assert.deepEqual(Array.from(result), [0n, 0n, 1n, 1n, 1n]);
