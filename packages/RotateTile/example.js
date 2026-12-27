'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Uint8Array([1, 2, 3, 4, 5, 6]), 3);
assert.ok(result instanceof Uint8Array);
assert.deepEqual(Array.from(result), [4, 1, 5, 2, 6, 3]);
