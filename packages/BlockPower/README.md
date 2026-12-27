# BlockPower

Measure mean squared PCM16 energy by block.

Option is positive block length. Includes the last partial block. Returns integer mean squares in sample units. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from blockpower import run

assert run([3, 4, -32768], 2) == [12, 1073741824]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py BlockPower` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int16Array([3, 4, -32768]), 2);
console.log(result); // BigUint64Array
```

## Native API

```blood
bk_blockpower(data:[i16], option:u64, mut out:[u64]) -> u64
```

Use the generated **build/blockpower.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
