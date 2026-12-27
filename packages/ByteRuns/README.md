# ByteRuns

Encode repeated bytes into count/value pairs for simple masks.

Each run occupies two bytes, count first. Runs longer than 255 split at that limit. Reserve twice the input length. Incompressible data can double in size.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from byteruns import encode

assert encode(b"AAAB") == bytes([3, 65, 1, 66])
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py ByteRuns` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Uint8Array([1, 1, 2]));
console.log(result); // Uint8Array
```

## Native API

```blood
bk_byteruns(data:[u8], mut out:[u8]) -> u64
```

Use the generated **build/byteruns.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
