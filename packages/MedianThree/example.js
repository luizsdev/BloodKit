'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int32Array([2, 99, 3, 4]));
assert.ok(result instanceof Int32Array);
assert.deepEqual(Array.from(result), [2, 3, 4, 4]);
