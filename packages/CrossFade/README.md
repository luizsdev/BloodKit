# CrossFade

Blend two equal-length PCM16 clips with a linear ramp.

Input arrays represent a mono overlap region. First sample comes from the first input and last from the second. A singleton uses the first. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from crossfade import run

assert run([10, 10, 10], [0, 0, 0]) == [10, 5, 0]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py CrossFade` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int16Array([10, 10, 10]), new Int16Array([0, 0, 0]));
console.log(result); // Int16Array
```

## Native API

```blood
bk_crossfade(data:[i16], other:[i16], mut out:[i16]) -> u64
```

Use the generated **build/crossfade.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
