# LineFold

Normalize CRLF and CR to LF without decoding text.

Works on ASCII-compatible byte encodings. All other bytes pass through. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from linefold import run

assert run([65, 13, 10, 66, 13]) == [65, 10, 66, 10]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py LineFold` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Uint8Array([65, 13, 10, 66, 13]));
console.log(result); // Uint8Array
```

## Native API

```blood
bk_linefold(data:[u8], mut out:[u8]) -> u64
```

Use the generated **build/linefold.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
