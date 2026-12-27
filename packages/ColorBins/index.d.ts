/** Count coarse RGB colors in an RGBA image while ignoring transparent pixels. */
declare function ColorBins(rgba: Uint8Array): BigUint64Array;
export = ColorBins;
