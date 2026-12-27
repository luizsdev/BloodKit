'use strict';
const native = require('./build/binding.node');

// Return a BigInt64Array view over a fresh output buffer.
module.exports = function run(data) {
  const capacity = Math.max(1, Math.floor(1));
  return native(capacity, data);
};
