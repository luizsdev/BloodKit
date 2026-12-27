# SetOverlap

Intersect two sorted ID lists without duplicates.

Both arrays must be nondecreasing. Returns distinct common IDs. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from setoverlap import run

assert run([1, 1, 2, 4], [1, 1, 3, 4]) == [1, 4]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py SetOverlap` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int32Array([1, 1, 2, 4]), new Int32Array([1, 1, 3, 4]));
console.log(result); // Int32Array
```

## Native API

```blood
bk_setoverlap(data:[i32], other:[i32], mut out:[i32]) -> u64
```

Use the generated **build/setoverlap.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
