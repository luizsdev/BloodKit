'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int16Array([0, -32768, 32767, 0, 32767]), 32767);
assert.ok(result instanceof BigUint64Array);
assert.deepEqual(Array.from(result), [1n, 3n, 4n, 5n]);
