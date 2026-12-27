'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int32Array([-3, 0, 0, 4, 2, 6, 8, 9]));
assert.ok(result instanceof Int32Array);
assert.deepEqual(Array.from(result), [-3, 6, 8, 9]);
