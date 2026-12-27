'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int32Array([5, 10, -2, 0]), new Int32Array([0, 10]));
assert.ok(result instanceof BigUint64Array);
assert.deepEqual(Array.from(result), [1n, 2n, 0n, 1n]);
