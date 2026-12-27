'use strict';
const assert = require('node:assert/strict');
const run = require('./index.js');
const result = run(new Uint32Array([97, 98]), new Uint32Array([97, 98, 99]));
assert.ok(result instanceof BigUint64Array);
assert.deepEqual(Array.from(result), [1n]);
assert.equal(run('kitten', 'sitting')[0], 3n);
assert.equal(run('🐱', '')[0], 1n);
