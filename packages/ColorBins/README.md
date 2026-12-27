# ColorBins

Count coarse RGB colors in an RGBA image while ignoring transparent pixels.

Each channel uses its top three bits. Reserve 512 UInt64 slots. Bin index is 64 × red + 8 × green + blue after quantization. A pixel with nonzero alpha contributes one vote.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from colorbins import histogram

assert histogram(bytes([255, 0, 0, 255]))[448] == 1
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py ColorBins` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Uint8Array([255, 0, 0, 255]));
console.log(result); // BigUint64Array
```

## Native API

```blood
bk_colorbins(rgba:[u8], mut out:[u64]) -> u64
```

Use the generated **build/colorbins.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
