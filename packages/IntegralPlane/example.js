'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Uint8Array([1, 2, 3, 4]), 2);
assert.ok(result instanceof BigUint64Array);
assert.deepEqual(Array.from(result), [1n, 3n, 4n, 10n]);
