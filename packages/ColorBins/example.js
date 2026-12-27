'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Uint8Array([255, 0, 0, 255]));
assert.ok(result instanceof BigUint64Array);
assert.equal(result[448], 1n);
assert.equal(result.length, 512);
