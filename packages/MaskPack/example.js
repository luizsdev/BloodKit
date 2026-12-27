'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Uint8Array([255, 0, 10, 11, 0, 0, 0, 1, 20]), 10);
assert.ok(result instanceof Uint8Array);
assert.deepEqual(Array.from(result), [176, 128]);
