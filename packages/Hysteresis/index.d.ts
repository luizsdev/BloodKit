/** Convert noisy sensor readings into a stable binary state. */
declare function Hysteresis(data: Int32Array, other: Int32Array): Uint8Array;
export = Hysteresis;
