/** Calculate sliding window totals over signed sensor readings. */
declare function RollingSum(values: Int32Array, window: number): BigInt64Array;
export = RollingSum;
