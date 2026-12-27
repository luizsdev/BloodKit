# ByteFind

Locate overlapping occurrences of a literal byte string.

Second input is a nonempty needle. Returns start offsets. Direct comparison is best for short needles. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from bytefind import run

assert run([65, 65, 65], [65, 65]) == [0, 1]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py ByteFind` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Uint8Array([65, 65, 65]), new Uint8Array([65, 65]));
console.log(result); // BigUint64Array
```

## Native API

```blood
bk_bytefind(data:[u8], other:[u8], mut out:[u64]) -> u64
```

Use the generated **build/bytefind.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
