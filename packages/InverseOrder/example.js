'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int32Array([2, 0, 3, 1]));
assert.ok(result instanceof Int32Array);
assert.deepEqual(Array.from(result), [1, 3, 0, 2]);
