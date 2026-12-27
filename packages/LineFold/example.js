'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Uint8Array([65, 13, 10, 66, 13]));
assert.ok(result instanceof Uint8Array);
assert.deepEqual(Array.from(result), [65, 10, 66, 10]);
