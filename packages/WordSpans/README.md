# WordSpans

Index whitespace-delimited tokens without copying words.

ASCII whitespace separates tokens. Returns half-open byte offset pairs. Output capacity in elements for N input elements is `N+1`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from wordspans import run

assert run([32, 65, 9, 66, 67]) == [1, 2, 3, 5]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py WordSpans` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Uint8Array([32, 65, 9, 66, 67]));
console.log(result); // BigUint64Array
```

## Native API

```blood
bk_wordspans(data:[u8], mut out:[u64]) -> u64
```

Use the generated **build/wordspans.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
