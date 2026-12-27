# AsOfJoin

Match events to the latest earlier or simultaneous reference.

Both arrays contain nondecreasing timestamps in the same units. Returns zero-based positions in the second array or -1 before the first reference. Ties use the last position. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from asofjoin import run

assert run([1, 3, 4, 9], [2, 3, 3, 8]) == [-1, 2, 2, 3]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py AsOfJoin` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int32Array([1, 3, 4, 9]), new Int32Array([2, 3, 3, 8]));
console.log(result); // BigInt64Array
```

## Native API

```blood
bk_asofjoin(data:[i32], other:[i32], mut out:[i64]) -> u64
```

Use the generated **build/asofjoin.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
