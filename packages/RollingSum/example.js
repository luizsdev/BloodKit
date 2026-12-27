'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int32Array([5, -4, 6, 8]), 2);
assert.ok(result instanceof BigInt64Array);
assert.deepEqual(Array.from(result), [1n, 2n, 14n]);
