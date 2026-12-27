'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Int16Array([3, 4, -32768]), 2);
assert.ok(result instanceof BigUint64Array);
assert.deepEqual(Array.from(result), [12n, 1073741824n]);
