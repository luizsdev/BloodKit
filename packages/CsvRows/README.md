# CsvRows

Index CSV records while respecting quoted newlines.

Returns offsets of non-phantom row starts for LF or CRLF CSV. Quoted fields support doubled quotes. Rejects unbalanced quotes. Assumes otherwise well-formed input. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from csvrows import run

assert run([34, 65, 10, 66, 34, 13, 10, 67, 10]) == [0, 7]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py CsvRows` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Uint8Array([34, 65, 10, 66, 34, 13, 10, 67, 10]));
console.log(result); // BigUint64Array
```

## Native API

```blood
bk_csvrows(data:[u8], mut out:[u64]) -> u64
```

Use the generated **build/csvrows.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
