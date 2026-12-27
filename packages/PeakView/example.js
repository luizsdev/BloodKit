'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int16Array([-5, 9, 4, -1]), 3);
assert.ok(result instanceof Int16Array);
assert.deepEqual(Array.from(result), [-5, 9, -1, -1]);
