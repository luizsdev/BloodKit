'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int32Array([-1, 2, 4, 8, 9, 9, 10, 10]), new Int32Array([0, 0, 5, 5]));
assert.ok(result instanceof Int32Array);
assert.deepEqual(Array.from(result), [0, 2, 4, 5, 0, 0, 0, 0]);
