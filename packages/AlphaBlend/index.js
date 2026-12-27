'use strict';
const native = require('./build/binding.node');

// Return a Uint8Array view over a fresh output buffer.
module.exports = function run(data, other) {
  const capacity = Math.max(1, Math.floor(Math.floor(data.length/4)*3));
  return native(capacity, data, other);
};
