'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int32Array([1, 3, 2, 4, 6, 9]), new Int32Array([0, 8]));
assert.ok(result instanceof Int32Array);
assert.deepEqual(Array.from(result), [0, 1, 4, 6]);
