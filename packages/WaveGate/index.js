'use strict';
const native = require('./build/binding.node');

// Return a BigUint64Array view over a fresh output buffer.
module.exports = function run(data, high, low) {
  const capacity = Math.max(1, Math.floor(2*data.length));
  return native(capacity, data, high, low);
};
