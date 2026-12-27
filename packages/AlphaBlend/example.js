'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Uint8Array([255, 0, 0, 128, 0, 0, 0, 0]), new Uint8Array([0, 0, 255]));
assert.ok(result instanceof Uint8Array);
assert.deepEqual(Array.from(result), [128, 0, 127, 0, 0, 255]);
