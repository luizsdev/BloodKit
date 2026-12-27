'use strict';
const native = require('./build/binding.node');

// Return a BigInt64Array view over a fresh output buffer.
module.exports = function run(data, window) {
  const capacity = Math.max(1, Math.floor(data.length));
  return native(capacity, data, window);
};
