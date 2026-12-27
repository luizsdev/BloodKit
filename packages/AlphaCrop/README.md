# AlphaCrop

Trim transparent borders from RGBA sprites.

Input is packed RGBA8 with a positive row width. Pixels at or above the alpha threshold (1–255) are kept. Reserve four UInt64 slots for left, top, exclusive right and exclusive bottom. Fully transparent frames yield no bounds.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from alphacrop import bounds

assert bounds(bytes(15) + bytes([255]), 2) == [1, 1, 2, 2]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py AlphaCrop` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Uint8Array([0, 0, 0, 0, 0, 0, 0, 255]), 2, 1);
console.log(result); // BigUint64Array
```

## Native API

```blood
bk_alphacrop(rgba:[u8], width:u64, threshold:u8, mut out:[u64]) -> u64
```

Use the generated **build/alphacrop.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
