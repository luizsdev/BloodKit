/** Find the bounding box and pixel count of changes between two RGBA frames. */
declare function PixelDiff(a: Uint8Array, b: Uint8Array, width: number, threshold: number): BigUint64Array;
export = PixelDiff;
