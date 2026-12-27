'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int32Array([2, 2, 5]), new Int32Array([10, -3, 8]));
assert.ok(result instanceof BigInt64Array);
assert.deepEqual(Array.from(result), [2n, 7n, 5n, 8n]);
