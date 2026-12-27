# MaskPack

Bit-pack a grayscale mask for compact storage.

Option is an inclusive threshold from 0 to 255. Most significant bit first with zero padding. Output capacity in elements for N input elements is `(N+7)//8`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from maskpack import run

assert run([255, 0, 10, 11, 0, 0, 0, 1, 20], 10) == [176, 128]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py MaskPack` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Uint8Array([255, 0, 10, 11, 0, 0, 0, 1, 20]), 10);
console.log(result); // Uint8Array
```

## Native API

```blood
bk_maskpack(data:[u8], option:u64, mut out:[u8]) -> u64
```

Use the generated **build/maskpack.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
