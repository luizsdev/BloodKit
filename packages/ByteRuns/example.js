'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Uint8Array([1, 1, 2]));
assert.ok(result instanceof Uint8Array);
assert.deepEqual(Array.from(result), [2, 1, 1, 2]);
