'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int32Array([1, 4, 10, 11]), 3);
assert.ok(result instanceof BigUint64Array);
assert.deepEqual(Array.from(result), [0n, 2n, 2n, 4n]);
