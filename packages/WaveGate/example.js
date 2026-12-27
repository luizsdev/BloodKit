'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int16Array([0, -10, 7, 2, 15]), 10, 3);
assert.ok(result instanceof BigUint64Array);
assert.deepEqual(Array.from(result), [1n, 3n, 4n, 5n]);
