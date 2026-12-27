'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int16Array([10, 10, 10]), new Int16Array([0, 0, 0]));
assert.ok(result instanceof Int16Array);
assert.deepEqual(Array.from(result), [10, 5, 0]);
