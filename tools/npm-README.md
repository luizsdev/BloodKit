# BloodKit

46 synchronous native modules for images, audio, text, time series, tables and geometry.
Use an arm64 Node.js process on **macOS 15+ with Apple Silicon**.

## Install from npm

Use **Node.js 20+** on Apple Silicon. The [bloodkit npm package](https://www.npmjs.com/package/bloodkit) includes all 46 native modules and their TypeScript declarations. No Blood compiler is required.

```sh
npm install bloodkit
```

If you use Rosetta, check that `node -p "process.platform + ' ' + process.arch"` prints `darwin arm64`. For other targets, see [building from source](https://github.com/luizsdev/BloodKit#native-packages).

## JavaScript

Save this CommonJS example as `example.cjs` and run `node example.cjs`.

```js
const distance = require('bloodkit/TextDistance');
const { LineIndex } = require('bloodkit');

console.log(distance('kitten', 'sitting')[0]); // 3n
console.log([...LineIndex(Buffer.from('one\ntwo'))]); // [0n, 4n]
```

`TextDistance` counts edits between Unicode code point sequences. `LineIndex` returns the starting byte offset of each line. Both return a `BigUint64Array`, so the values are JavaScript BigInts.

## TypeScript

Types are included from v0.1.1 onward. For CommonJS, target ES2020 or newer.

```ts
import kit = require('bloodkit');
import distance = require('bloodkit/TextDistance');

const score: bigint = distance('kitten', 'sitting')[0];
const starts: BigUint64Array = kit.LineIndex(new Uint8Array([65, 10, 66]));
console.log(score, [...starts]); // 3n [0n, 2n]
```

In native Node ESM, use `import kit from 'bloodkit'` and call `kit.LineIndex(...)`, or import the explicit file with `import lines from 'bloodkit/LineIndex/index.js'`. Node ESM does not resolve the CommonJS directory shorthand.

To list all modules, run `node -p "Object.keys(require('bloodkit'))"`. Module names are case-sensitive.

## API and examples

[Browse all 46 modules](https://github.com/luizsdev/BloodKit#native-packages) or start with [TextDistance](https://github.com/luizsdev/BloodKit/tree/main/packages/TextDistance) and [LineIndex](https://github.com/luizsdev/BloodKit/tree/main/packages/LineIndex).

Use the typed array shown in each example. A Node.js Buffer works for Uint8Array inputs.
SharedArrayBuffer is unsupported. Run large synchronous workloads in a worker.

[MIT license](https://github.com/luizsdev/BloodKit/blob/main/LICENSE)
