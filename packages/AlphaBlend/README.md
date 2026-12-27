# AlphaBlend

Flatten RGBA onto a solid RGB background.

Straight RGBA8 over three background bytes, rounded to nearest in encoded space. Returns packed RGB. Output capacity in elements for N input elements is `N//4*3`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from alphablend import run

assert run([255, 0, 0, 128, 0, 0, 0, 0], [0, 0, 255]) == [128, 0, 127, 0, 0, 255]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py AlphaBlend` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Uint8Array([255, 0, 0, 128, 0, 0, 0, 0]), new Uint8Array([0, 0, 255]));
console.log(result); // Uint8Array
```

## Native API

```blood
bk_alphablend(data:[u8], other:[u8], mut out:[u8]) -> u64
```

Use the generated **build/alphablend.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
