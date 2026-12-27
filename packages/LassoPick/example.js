'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int16Array([1, 1, 2, 2, 4, 4]), new Int16Array([0, 0, 2, 0, 2, 2, 0, 2]));
assert.ok(result instanceof Uint8Array);
assert.deepEqual(Array.from(result), [1, 1, 0]);
