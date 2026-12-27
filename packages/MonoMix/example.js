'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int16Array([100, -50, -300, 100]), 2);
assert.ok(result instanceof Int16Array);
assert.deepEqual(Array.from(result), [25, -100]);
