/** Compute Levenshtein distance between two Unicode code point sequences. */
declare function TextDistance(a: string | Uint32Array, b: string | Uint32Array): BigUint64Array;
export = TextDistance;
