/** Find active spans in mono PCM16 audio using separate opening and closing levels. */
declare function WaveGate(samples: Int16Array, high: number, low: number): BigUint64Array;
export = WaveGate;
