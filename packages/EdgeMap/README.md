# EdgeMap

Highlight horizontal and vertical contrast in grayscale rasters.

Option is positive width. Output is the larger absolute difference against the left and upper neighbors. Missing neighbors contribute zero. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from edgemap import run

assert run([10, 15, 0, 100], 2) == [0, 5, 10, 100]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py EdgeMap` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Uint8Array([10, 15, 0, 100]), 2);
console.log(result); // Uint8Array
```

## Native API

```blood
bk_edgemap(data:[u8], option:u64, mut out:[u8]) -> u64
```

Use the generated **build/edgemap.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
