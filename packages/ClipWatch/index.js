'use strict';
const native = require('./build/binding.node');

// Return a BigUint64Array view over a fresh output buffer.
module.exports = function run(data, option) {
  const capacity = Math.max(1, Math.floor(data.length+1));
  return native(capacity, data, option);
};
