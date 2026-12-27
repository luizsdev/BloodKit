# RangeMerge

Coalesce overlapping or adjacent intervals in sorted timelines.

Supply flat Int32 start/end pairs sorted by start. Each span is half-open. Empty spans are skipped and inverted or unsorted inputs are rejected. Reserve as many output elements as inputs.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from rangemerge import merge

assert merge([-3, 0, 0, 4, 2, 6, 8, 9]) == [-3, 6, 8, 9]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py RangeMerge` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int32Array([-3, 0, 0, 4, 2, 6, 8, 9]));
console.log(result); // Int32Array
```

## Native API

```blood
bk_rangemerge(pairs:[i32], mut out:[i32]) -> u64
```

Use the generated **build/rangemerge.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
