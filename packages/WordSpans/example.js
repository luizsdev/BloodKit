'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Uint8Array([32, 65, 9, 66, 67]));
assert.ok(result instanceof BigUint64Array);
assert.deepEqual(Array.from(result), [1n, 2n, 3n, 5n]);
