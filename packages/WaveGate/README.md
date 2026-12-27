# WaveGate

Find active spans in mono PCM16 audio using separate opening and closing levels.

Set open level from 1 to 32768 and close level from 0 to open level. A sample at or above the open level starts a span. A magnitude at or below the close level ends it unless it also reaches the open level. Output is a flat sequence of half-open sample index pairs. Reserve twice the sample count. This is amplitude gating, not speech classification.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from wavegate import spans

assert spans([0, -10, 7, 2, 15], 10, 3) == [1, 3, 4, 5]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py WaveGate` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int16Array([0, -10, 7, 2, 15]), 10, 3);
console.log(result); // BigUint64Array
```

## Native API

```blood
bk_wavegate(samples:[i16], high:i32, low:i32, mut out:[u64]) -> u64
```

Use the generated **build/wavegate.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
