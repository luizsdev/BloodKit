'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int32Array([1, 1, 2, 4]), new Int32Array([1, 1, 3, 4]));
assert.ok(result instanceof Int32Array);
assert.deepEqual(Array.from(result), [1, 4]);
