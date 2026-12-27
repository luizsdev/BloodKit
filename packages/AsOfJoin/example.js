'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int32Array([1, 3, 4, 9]), new Int32Array([2, 3, 3, 8]));
assert.ok(result instanceof BigInt64Array);
assert.deepEqual(Array.from(result), [-1n, 2n, 2n, 3n]);
