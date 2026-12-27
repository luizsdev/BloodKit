# PeakScale

Normalize a mono PCM16 recording to a target peak.

Option is the desired absolute maximum from 0 to 32767. Silent input remains silent. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from peakscale import run

assert run([500, 0, -1000], 100) == [50, 0, -100]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py PeakScale` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int16Array([500, 0, -1000]), 100);
console.log(result); // Int16Array
```

## Native API

```blood
bk_peakscale(data:[i16], option:u64, mut out:[i16]) -> u64
```

Use the generated **build/peakscale.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
