/** Trim transparent borders from RGBA sprites. */
declare function AlphaCrop(rgba: Uint8Array, width: number, threshold: number): BigUint64Array;
export = AlphaCrop;
