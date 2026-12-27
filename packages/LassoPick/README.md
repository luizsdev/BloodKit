# LassoPick

Select points inside a freehand polygon.

First array contains Int16 XY points. Second is a closed-by-implication polygon with at least three vertices. Returns an even-odd inclusion mask including boundary hits. Output capacity in elements for N input elements is `N//2`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from lassopick import run

assert run([1, 1, 2, 2, 4, 4], [0, 0, 2, 0, 2, 2, 0, 2]) == [1, 1, 0]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py LassoPick` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int16Array([1, 1, 2, 2, 4, 4]), new Int16Array([0, 0, 2, 0, 2, 2, 0, 2]));
console.log(result); // Uint8Array
```

## Native API

```blood
bk_lassopick(data:[i16], other:[i16], mut out:[u8]) -> u64
```

Use the generated **build/lassopick.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
