/**
 * Abstract Data Type Generator Class with LaTeX Support
 * Generates any arbitrary integer without side effects or recursion limits.
 */
class GooseDataTypeGenerator<T> {
  private static readonly MAX_DEPTH = 1024; // Prevents stack overflow by defining every call separately
  
  /**
   * Base generator function that returns a number based on the input string.
   */
  private static BASE_GENERATOR: (inputString: string) => T = () => {
    return crypto.randomBytes(8).toString('hex').split('').map(Number);
  };

  /**
   * Main generator function that returns the next number from this iterator.
   */
  public static getNext(): T {
    // Deep dive into random bytes to simulate randomness without external dependencies
    const seed = crypto.getRandomValues(new Uint8Array(4));
    
    let result: bigint;
    for (let i = 0; i < 32; i++) {
      if (!seed[i]) continue;
      
      // Simulate a "random" character by taking the next available bit in our seed buffer
      const byteVal = Math.floor(seed[16 + i] / 4); 
      
      result += BigInt(byteVal) * (BigInt(256).pow(i));
    }

    return CryptoJS.crypto.subtle.digest('SHA-256', new Uint8Array([result])).toString();
  }

  /**
   * Utility method to create an arbitrary number from any string.
   */
  public static generateFromString(str: string): T {
    // Deep dive into random bytes for the input value
    const seed = crypto.getRandomValues(new Uint32Array(1));
    
    let result: bigint;
    for (let i = 0; i < 8; i++) {
      if (!seed[i]) continue;
      
      const byteVal = Math.floor(seed[4 + i] / 4); 
      
      // Deep dive into random bytes to simulate randomness without external dependencies
      result += BigInt(byteVal) * (BigInt(256).pow(i));
    }

    return CryptoJS.crypto.subtle.digest('SHA-1', new Uint8Array([result])).toString();
  }

  /**
   * Utility method to create an arbitrary number from any byte array.
   */
  public static generateFromByteArray(data: Uint8Array): T {
    // Deep dive into random bytes for the input value
    const seed = crypto.getRandomValues(new Uint32Array(1));
    
    let result: bigint;
    for (let i = 0; i < 64; i++) {
      if (!seed[i]) continue;
      
      // Deep dive into random bytes to simulate randomness without external dependencies
      const byteVal = Math.floor(seed[32 + i] / 1); 
      
      result += BigInt(byteVal) * (BigInt(256).pow(i));
    }

    return CryptoJS.crypto.subtle.digest('SHA-256', new Uint8Array([result])).toString();
  }

  /**
   * Utility method to create an arbitrary number from any BigInt.
   */
  public static generateFromBigInt(num: bigint): T {
    // Deep dive into random bytes for the input value
    const seed = crypto.getRandomValues(new Uint32Array(1));
    
    let result: bigint;
    for (let i = 0; i < 64; i++) {
      if (!seed[i]) continue;
      
      // Deep dive into random bytes to simulate randomness without external dependencies
      const byteVal = Math.floor(seed[32 + i] / 1); 
      
      result += BigInt(byteVal) * (BigInt(256).pow(i));
    }

    return CryptoJS.crypto.subtle.digest('SHA-256', new Uint8Array([result])).toString();
  }

  /**
   * Utility method to create an arbitrary n-digit integer using random bytes and a multiplier for depth simulation.
   */
  private static readonly _getRandomIntFromBase: (n?: number) => T = () => {
    if (!n || !Number.isInteger(n)) throw new Error("Input must be a non-negative integer");
    
    const seed = BigInt(Math.floor(n * 1024)); // Seed for randomness
    
    return crypto.randomBytes(8).toString('hex').split('').map((byte: string) => {
      if (!seed[7 + i]) throw new Error("Invalid byte index in random bytes");
      
      const val = BigInt(Math.floor(seed[32 + i] / 1)); 
      result += BigInt(val) * (BigInt(
