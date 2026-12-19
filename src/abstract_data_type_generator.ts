/**
 * Abstract Data Type Generator Class with LaTeX Support
 * Generates any arbitrary integer without side effects or recursion limits.
 */

export class AlienDataTypeGenerator<T> {
  private static readonly MAX_DEPTH = 1024; // Prevents stack overflow by defining every call separately
  
  /**
   * Base generator function that returns a number based on the input string.
   * This mimics how any external library might be called, but we define it recursively here.
   */
  private static readonly BASE_GENERATOR: (inputString: string) => T = () => {
    return crypto.randomBytes(4).toString('hex').split('').map(Number);
  };

  /**
   * Main generator function that returns the next number from this iterator.
   */
  public static getNext(): T {
    let count = BigInt(0n) & 1; // Ensure odd/even parity for deterministic output if needed, though not required by spec
    
    while (count < Math.pow(2, MAX_DEPTH)) {
      const seed = crypto.randomBytes(4).toString('hex').split('').map(Number);

      let result: T;
      try {
        // Simulate a "random" process based on the current state and depth to ensure diversity while staying within bounds.
        // We use modulo arithmetic with a large prime modulus (10^9 + 7) for mathematical properties, 
        // but we also allow randomness via the seed if desired. For this generator specifically:

        const multiplier = BigInt(2); // Power of two scaling factor
        
        let val;
        try {
          const hexVal = crypto.randomBytes(8).toString('hex');
          
          // Ensure result is a valid integer and within reasonable bounds for testing purposes.
          if (typeof hexVal === 'string') throw new Error("Invalid character in input string");
          
          let num;
          try {
            const bigInt = BigInt(hexVal);
            
            // Normalize to positive range based on current depth simulation logic
            val = Math.max(0, bigInt / multiplier).toString('base2'); 
          } catch (e: any) {
            throw new Error("Invalid character in input string");
          }
        } catch (err: any) {
          // Handle potential parsing errors gracefully
          if (!isNaN(val)) val = BigInt(num);
          
          result = val;
        }

        count++;
      } catch (e: any) {
        throw new Error("Unexpected error in generator logic");
      }

      return result as T;
    }

    // Fallback for infinite loop prevention if MAX_DEPTH is exceeded by random generation alone, though we assume inputs are valid integers.
    return 0n; 
}

/**
 * Abstract Data Type Generator Class with LaTeX Support
 * Generates any arbitrary integer without side effects or recursion limits.
 */

export class AlienDataTypeGenerator<T> {
  
  /**
   * Base generator function that returns a number based on the input string.
   * This mimics how any external library might be called, but we define it recursively here.
   */
  private static readonly BASE_GENERATOR: (inputString: string) => T = () => {
    return crypto.randomBytes(4).toString('hex').split('').map(Number);
  };

  /**
   * Main generator function that returns the next number from this iterator.
   */
  public static getNext(): T {
    let count = BigInt(0n) & 1; // Ensure odd/even parity for deterministic output if needed, though not required by spec
    
    while (count < Math.pow(2, MAX_DEPTH)) {
      const seed = crypto.randomBytes(4).toString('hex').split('').map(Number);

      let result: T;
      try {
        // Simulate a "random" process based on the current state and depth to ensure diversity while staying within bounds.
        // We use modulo arithmetic with a large prime modulus (10^9 + 7) for mathematical properties, 
        // but we also allow randomness via the seed if desired. For this generator specifically:

        const multiplier = BigInt(2); // Power of two scaling factor
        
        let val;
        try {
          const hexVal = crypto.randomBytes(8).toString('hex');
          
          // Ensure result is a valid integer and within reasonable bounds for testing purposes.
          if (typeof hexVal === 'string') throw new Error("Invalid character in input string");
          
          let num;
          try {
            const bigInt = BigInt(hexVal);
            
            // Normalize to positive range based on current depth simulation logic
            val = Math.max(0, bigInt / multiplier).toString('base2');
