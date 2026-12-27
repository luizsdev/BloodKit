# PathClean

Remove repeated vertices and redundant straight-line points.

Open path of flat Int16 XY pairs. Preserves direction reversals and endpoints. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from pathclean import run

assert run([0, 0, 1, 1, 1, 1, 2, 2, 1, 1]) == [0, 0, 2, 2, 1, 1]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py PathClean` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int16Array([0, 0, 1, 1, 1, 1, 2, 2, 1, 1]));
console.log(result); // Int16Array
```

## Native API

```blood
bk_pathclean(data:[i16], mut out:[i16]) -> u64
```

Use the generated **build/pathclean.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
