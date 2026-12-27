# InverseOrder

Invert a sort permutation to recover original row positions.

Requires a permutation of indices from zero to N minus one. Invalid or duplicate entries fail. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from inverseorder import run

assert run([2, 0, 3, 1]) == [1, 3, 0, 2]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py InverseOrder` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int32Array([2, 0, 3, 1]));
console.log(result); // Int32Array
```

## Native API

```blood
bk_inverseorder(data:[i32], mut out:[i32]) -> u64
```

Use the generated **build/inverseorder.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
