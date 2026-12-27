'use strict';
const native = require('./build/binding.node');

// Return a BigUint64Array view over a fresh output buffer.
module.exports = function run(data, other) {
  if (typeof data === 'string') data = Uint32Array.from(data, c => c.codePointAt(0));
  if (typeof other === 'string') other = Uint32Array.from(other, c => c.codePointAt(0));
  // The kernel stores a single row for the second argument.
  if (other.length > data.length) [data, other] = [other, data];
  const capacity = other.length + 1;
  return native(capacity, data, other);
};
