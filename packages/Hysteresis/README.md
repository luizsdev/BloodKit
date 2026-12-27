# Hysteresis

Convert noisy sensor readings into a stable binary state.

Second array is [low, high] with low below high. Initially off. Switch on at high and off at low. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from hysteresis import run

assert run([0, 7, 5, 3, 6], [3, 7]) == [0, 1, 1, 0, 0]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py Hysteresis` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int32Array([0, 7, 5, 3, 6]), new Int32Array([3, 7]));
console.log(result); // Uint8Array
```

## Native API

```blood
bk_hysteresis(data:[i32], other:[i32], mut out:[u8]) -> u64
```

Use the generated **build/hysteresis.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
