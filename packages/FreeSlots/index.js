'use strict';
const native = require('./build/binding.node');

// Return an Int32Array view over a fresh output buffer.
module.exports = function run(data, other) {
  const capacity = Math.max(1, Math.floor(data.length+2));
  return native(capacity, data, other);
};
