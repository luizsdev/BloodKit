'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int16Array([0, -2, 0, 4, 2, -1]));
assert.ok(result instanceof BigUint64Array);
assert.deepEqual(Array.from(result), [3n, 5n]);
