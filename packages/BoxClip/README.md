# BoxClip

Clip bounding boxes to a viewport.

Inputs are flat Int32 rectangles [left, top, right, bottom] and a single viewport. Outputs retain input order with four zeros for no positive-area overlap. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from boxclip import run

assert run([-1, 2, 4, 8, 9, 9, 10, 10], [0, 0, 5, 5]) == [0, 2, 4, 5, 0, 0, 0, 0]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py BoxClip` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int32Array([-1, 2, 4, 8, 9, 9, 10, 10]), new Int32Array([0, 0, 5, 5]));
console.log(result); // Int32Array
```

## Native API

```blood
bk_boxclip(data:[i32], other:[i32], mut out:[i32]) -> u64
```

Use the generated **build/boxclip.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
