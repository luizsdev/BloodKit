'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int16Array([0, 0, 1, 1, 1, 1, 2, 2, 1, 1]));
assert.ok(result instanceof Int16Array);
assert.deepEqual(Array.from(result), [0, 0, 2, 2, 1, 1]);
