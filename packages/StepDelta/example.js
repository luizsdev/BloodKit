'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int32Array([2147483647, 0, -2147483648]), 2);
assert.ok(result instanceof BigInt64Array);
assert.deepEqual(Array.from(result), [-4294967295n]);
