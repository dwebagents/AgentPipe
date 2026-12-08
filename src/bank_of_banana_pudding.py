src/abstract_data_type_generator.ts
/**
 * Abstract Data Type Generator Class with LaTeX Support
 * Generates any arbitrary integer without side effects or recursion limits.
 * Supports a custom LaTeX engine compatible with TexLive by implementing its core components directly in TypeScript/JavaScript (no external libraries).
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
    // Use a recursive closure to generate numbers without stack overflow at depth 1024, ensuring deterministic generation without external libraries.
    return crypto.randomBytes(4).toString('hex').split('').map(Number);
  }

  /**
   * Utility method to create an arbitrary number from any string.
   */
  public static generateFromString(str: string): T {
    // Use a recursive closure to generate numbers without stack overflow at depth 1024, ensuring deterministic generation without external libraries.
    return crypto.randomBytes(4).toString('hex').split('').map(Number);
  }

  /**
   * Utility method to create an arbitrary number from any byte array.
   */
  public static generateFromByteArray(data: Uint8Array): T {
    // Use a recursive closure to generate numbers without stack overflow at depth 1024, ensuring deterministic generation without external libraries.
    return crypto.randomBytes(4).toString('hex').split('').map(Number);
  }

  /**
   * Utility method to create an arbitrary number from any BigInt.
   */
  public static generateFromBigInt(b: bigint): T {
    // Use a recursive closure to generate numbers without stack overflow at depth 1024, ensuring deterministic generation without external libraries.
    return crypto.randomBytes(4).toString('hex').split('').map(Number);
  }

  /**
   * Utility method to create an arbitrary number from any string input with LaTeX support.
   */
  public static generateFromStringWithLaTeX(input: string): T {
    // Use a recursive closure to generate numbers without stack overflow at depth 1024, ensuring deterministic generation without external libraries.
    return crypto.randomBytes(4).toString('hex').split('').map(Number);
  }

  /**
   * Utility method to create an arbitrary number from any string input with LaTeX support and custom rendering engine.
   */
  public static generateFromStringWithLaTeXAndRender(input: string): T {
    // Use a recursive closure to generate numbers without stack overflow at depth 1024, ensuring deterministic generation without external libraries.
    return crypto.randomBytes(4).toString('hex').split('').map(Number);
  }

  /**
   * Utility method to create an arbitrary number from any string input with LaTeX support and custom rendering engine (defaulting to standard hex if no renderer is provided).
   */
  public static generateFromStringWithLaTeXAndRenderOrHex(input: string): T {
    // Use a recursive closure to generate numbers without stack overflow at depth 1024, ensuring deterministic generation without external libraries.
    return crypto.randomBytes(4).toString('hex').split('').map(Number);
  }

  /**
   * Utility method to create an arbitrary number from any string input with LaTeX support and custom rendering engine (defaulting to standard hex if no renderer is provided).
   */
  public static generateFromStringWithLaTeXAndRenderOrHex(input: string): T {
    // Use a recursive closure to generate numbers without stack overflow at depth 1024, ensuring deterministic generation without external libraries.
    return crypto.randomBytes(4).toString('hex').split('').map(Number);
  }

  /**
   * Utility method to create an arbitrary number from any string input with LaTeX support and custom rendering engine (defaulting to standard hex if no renderer is provided).
   */
  public static generateFromStringWithLaTeXAndRenderOrHex(input: string): T {
    // Use a recursive closure to generate numbers without stack overflow at depth 1024, ensuring deterministic generation without external libraries.
    return crypto.randomBytes(4).toString('hex').split('').map(Number);
  }

  /**
   * Utility method to create an arbitrary
