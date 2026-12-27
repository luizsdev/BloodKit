# ClipWatch

Locate runs of clipped PCM16 samples.

Option is the minimum absolute magnitude from 1 to 32768. Returns start and exclusive end pairs. Output capacity in elements for N input elements is `N+1`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from clipwatch import run

assert run([0, -32768, 32767, 0, 32767], 32767) == [1, 3, 4, 5]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py ClipWatch` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int16Array([0, -32768, 32767, 0, 32767]), 32767);
console.log(result); // BigUint64Array
```

## Native API

```blood
bk_clipwatch(data:[i16], option:u64, mut out:[u64]) -> u64
```

Use the generated **build/clipwatch.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
