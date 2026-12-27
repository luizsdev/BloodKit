'use strict';
const native = require('./build/binding.node');

// Return an Int16Array view over a fresh output buffer.
module.exports = function run(data, block) {
  const capacity = Math.max(1, Math.floor(2*data.length));
  return native(capacity, data, block);
};
