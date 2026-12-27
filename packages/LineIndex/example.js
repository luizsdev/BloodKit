'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Uint8Array([65, 13, 10, 66, 10]));
assert.ok(result instanceof BigUint64Array);
assert.deepEqual(Array.from(result), [0n, 3n, 5n]);
