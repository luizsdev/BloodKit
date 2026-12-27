# TextDistance

Compute Levenshtein distance between two Unicode code point sequences.

Python converts strings to code points without normalization. Native inputs are UInt32 arrays. Reserve len(b)+1 UInt64 slots for the dynamic programming row. Only the first slot is returned. Time is quadratic for equal lengths. Bound untrusted input sizes.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from textdistance import distance

assert distance("kitten", "sitting") == 3
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py TextDistance` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Uint32Array([97, 98]), new Uint32Array([97, 98, 99]));
console.log(result); // BigUint64Array
```

## Native API

```blood
bk_textdistance(a:[u32], b:[u32], mut out:[u64]) -> u64
```

Use the generated **build/textdistance.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
