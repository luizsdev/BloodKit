'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int32Array([-15, -1, 5, 21]), 10);
assert.ok(result instanceof BigInt64Array);
assert.deepEqual(Array.from(result), [-20n, 0n, 10n, 20n]);
