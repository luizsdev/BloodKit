'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Uint8Array([255, 0, 0, 255, 0, 255, 0, 255]));
assert.ok(result instanceof Uint8Array);
assert.deepEqual(Array.from(result), [77, 149]);
