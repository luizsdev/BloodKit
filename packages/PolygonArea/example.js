'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int16Array([0, 0, 3, 0, 0, 3]));
assert.ok(result instanceof BigInt64Array);
assert.deepEqual(Array.from(result), [9n]);
