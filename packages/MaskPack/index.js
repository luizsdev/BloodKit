'use strict';
const native = require('./build/binding.node');

// Return a Uint8Array view over a fresh output buffer.
module.exports = function run(data, option) {
  const capacity = Math.max(1, Math.floor((data.length+7)/8));
  return native(capacity, data, option);
};
