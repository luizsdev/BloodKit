'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int32Array([0, 7, 5, 3, 6]), new Int32Array([3, 7]));
assert.ok(result instanceof Uint8Array);
assert.deepEqual(Array.from(result), [0, 1, 1, 0, 0]);
