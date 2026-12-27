'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Uint8Array([10, 15, 0, 100]), 2);
assert.ok(result instanceof Uint8Array);
assert.deepEqual(Array.from(result), [0, 5, 10, 100]);
