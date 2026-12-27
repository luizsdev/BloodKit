'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int16Array([0, 0, 5, 4, 8, 8]), new Int16Array([4, 4]));
assert.ok(result instanceof BigUint64Array);
assert.deepEqual(Array.from(result), [1n, 1n]);
