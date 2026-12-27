'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int32Array([0, 5, 5, 1, 7, 2]));
assert.ok(result instanceof BigUint64Array);
assert.deepEqual(Array.from(result), [1n, 4n]);
