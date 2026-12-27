# GroupTotals

Sum values by sorted key in one pass.

Keys are nondecreasing Int32 IDs. Second array supplies one signed value per key. Returns flat Int64 key/sum pairs. Output capacity in elements for N input elements is `2*N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from grouptotals import run

assert run([2, 2, 5], [10, -3, 8]) == [2, 7, 5, 8]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py GroupTotals` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int32Array([2, 2, 5]), new Int32Array([10, -3, 8]));
console.log(result); // BigInt64Array
```

## Native API

```blood
bk_grouptotals(data:[i32], other:[i32], mut out:[i64]) -> u64
```

Use the generated **build/grouptotals.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
