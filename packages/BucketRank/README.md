# BucketRank

Assign values to ordered histogram bins.

Second array holds strictly increasing thresholds. Returns the count of thresholds less than or equal to each value via binary search. Output capacity in elements for N input elements is `N`.

## Try it

Run from this directory with Blood 0.0.23 and Python 3.9+.

```sh
./build.sh
python3 example.py
```

```python
from bucketrank import run

assert run([5, 10, -2, 0], [0, 10]) == [1, 2, 0, 1]
```

## Node.js

From this package directory in a BloodKit checkout, run `python3 ../../tools/build_node.py BucketRank` and `node example.js`. See the [Node prerequisites](../../README.md#nodejs).

```js
const run = require('./index.js');
const result = run(new Int32Array([5, 10, -2, 0]), new Int32Array([0, 10]));
console.log(result); // BigUint64Array
```

## Native API

```blood
bk_bucketrank(data:[i32], other:[i32], mut out:[u64]) -> u64
```

Use the generated **build/bucketrank.h** from C. Slice lengths count elements. Pass non-null pointers, even for empty inputs, and a separate writable output buffer. A successful call returns the number of valid output elements plus one. Zero means invalid input, insufficient capacity or runtime failure. Discard the output on failure.

[Build, runtime and licensing notes](../../README.md#native-packages)
