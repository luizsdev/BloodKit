'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Uint8Array([65, 32, 47]));
assert.ok(result instanceof Uint8Array);
assert.deepEqual(Array.from(result), [65, 37, 50, 48, 37, 50, 70]);
