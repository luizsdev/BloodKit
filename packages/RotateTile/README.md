# RotateTile

Rotate a grayscale raster clockwise by 90 degrees.

Option is the positive source width in pixels. Output width is the original height. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from rotatetile import run

assert run([1, 2, 3, 4, 5, 6], 3) == [4, 1, 5, 2, 6, 3]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py RotateTile` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Uint8Array([1, 2, 3, 4, 5, 6]), 3);
console.log(result); // Uint8Array
```

## Native API

```blood
bk_rotatetile(data:[u8], option:u64, mut out:[u8]) -> u64
```

Use the generated **build/rotatetile.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
