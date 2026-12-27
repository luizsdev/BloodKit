# IntegralPlane

Build summed-area tables for constant-time rectangle sums.

Option is positive raster width. Each cell sums all grayscale samples above and left including itself. No padding. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from integralplane import run

assert run([1, 2, 3, 4], 2) == [1, 3, 4, 10]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py IntegralPlane` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Uint8Array([1, 2, 3, 4]), 2);
console.log(result); // BigUint64Array
```

## Native API

```blood
bk_integralplane(data:[u8], option:u64, mut out:[u64]) -> u64
```

Use the generated **build/integralplane.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
