# TabAlign

Expand tabs to aligned spaces in ASCII source.

Option sets tab width from 1 to 16. Columns reset at CR and LF. Counts bytes rather than Unicode display width. Output capacity in elements for N input elements is `16*N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from tabalign import run

assert run([65, 9, 66], 4) == [65, 32, 32, 32, 66]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py TabAlign` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Uint8Array([65, 9, 66]), 4);
console.log(result); // Uint8Array
```

## Native API

```blood
bk_tabalign(data:[u8], option:u64, mut out:[u8]) -> u64
```

Use the generated **build/tabalign.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
