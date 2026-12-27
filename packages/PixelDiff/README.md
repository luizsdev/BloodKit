# PixelDiff

Find the bounding box and pixel count of changes between two RGBA frames.

Pass tightly packed RGBA8 bytes of equal size, positive width and an inclusive threshold from 1 to 255. Any channel including alpha can trigger a hit. Reserve five UInt64 slots for left, top, exclusive right, exclusive bottom and changed pixel count. No changes produce an empty result.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from pixeldiff import diff

assert diff(bytes(8), bytes(7) + bytes([20]), 2, 20) == [1, 0, 2, 1, 1]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py PixelDiff` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Uint8Array([0, 0, 0, 0]), new Uint8Array([1, 1, 1, 1]), 1, 1);
console.log(result); // BigUint64Array
```

## Native API

```blood
bk_pixeldiff(a:[u8], b:[u8], width:u64, threshold:u8, mut out:[u64]) -> u64
```

Use the generated **build/pixeldiff.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
