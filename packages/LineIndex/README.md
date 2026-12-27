# LineIndex

Index byte offsets of line starts in logs and source files.

Recognizes LF, CR and CRLF. Always includes offset zero. A trailing newline creates a final empty line. Reserve input length plus one UInt64 slots.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from lineindex import starts

assert starts(b"a\r\nb\rc\n") == [0, 3, 5, 7]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py LineIndex` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Uint8Array([65, 13, 10, 66, 10]));
console.log(result); // BigUint64Array
```

## Native API

```blood
bk_lineindex(data:[u8], mut out:[u64]) -> u64
```

Use the generated **build/lineindex.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
