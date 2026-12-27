'use strict';
const native = require('./build/binding.node');

// Return a BigUint64Array view over a fresh output buffer.
module.exports = function run(data, other, width, threshold) {
  const capacity = Math.max(1, Math.floor(5));
  return native(capacity, data, other, width, threshold);
};
