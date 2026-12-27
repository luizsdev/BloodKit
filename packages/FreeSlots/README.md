# FreeSlots

Find unoccupied time inside a scheduling window.

Sorted start/end pairs may overlap. Second array is the half-open search window [start, end]. Returns flat pairs clipped to the window. Output capacity in elements for N input elements is `N+2`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from freeslots import run

assert run([1, 3, 2, 4, 6, 9], [0, 8]) == [0, 1, 4, 6]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py FreeSlots` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int32Array([1, 3, 2, 4, 6, 9]), new Int32Array([0, 8]));
console.log(result); // Int32Array
```

## Native API

```blood
bk_freeslots(data:[i32], other:[i32], mut out:[i32]) -> u64
```

Use the generated **build/freeslots.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
