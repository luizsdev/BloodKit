'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int16Array([500, 0, -1000]), 100);
assert.ok(result instanceof Int16Array);
assert.deepEqual(Array.from(result), [50, 0, -100]);
