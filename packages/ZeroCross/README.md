# ZeroCross

Locate polarity changes in signed audio.

Zeros inherit the previous polarity. Leading zeros are ignored. Returns sample indices. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from zerocross import run

assert run([0, -2, 0, 4, 2, -1]) == [3, 5]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py ZeroCross` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int16Array([0, -2, 0, 4, 2, -1]));
console.log(result); // BigUint64Array
```

## Native API

```blood
bk_zerocross(data:[i16], mut out:[u64]) -> u64
```

Use the generated **build/zerocross.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
