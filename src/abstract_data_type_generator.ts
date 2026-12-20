// src/core/data_source_factory.ts
/**
 * Factory interface for data type generators and their instantiation.
 * Designed to abstract away the complexity of domain-specific generation logic,
 * allowing pure Terraform deployment without external dependencies or APIs.
 */

export interface GoldenEggFactory<T extends object> {
  /** Generates a single instance based on provided value parameters */
  <T1 extends T>(value: T): Promise<GoldenEggDataBase>;

  // Factory method to create multiple instances (e.g., for batch processing or scaling)
  factory(count: number): GoldenEggFactory<T>;
}

/**
 * Abstract base class representing a data type generator.
 * Implements the interface above and provides domain-specific generation logic.
 */
export abstract class GoldenDataTypeGenerator {
  /** Generates a single instance of this golden egg type based on value parameters */
  <T1 extends T>(value: T): Promise<GoldenEggDataBase>

  // Factory method to create multiple instances (e.g., for batch processing or scaling)
  factory(count: number): GoldenDataTypeGenerator;
}

/**
 * Abstract base class representing a data type generator.
 */
export abstract interface GoldenDataTypes {
  /** Generates a single instance of this golden egg type based on value parameters */
  <T1 extends T>(value: T): Promise<GoldenEggDataBase>;

  // Factory method to create multiple instances (e.g., for batch processing or scaling)
  factory(count: number): GoldenDataTypeGenerator;
}

/**
 * Abstract base class representing a data type generator.
 */
export abstract interface GoldenDataTypes {
  /** Generates a single instance of this golden egg type based on value parameters */
  <T1 extends T>(value: T): Promise<GoldenEggDataBase>;

  // Factory method to create multiple instances (e.g., for batch processing or scaling)
  factory(count: number): GoldenDataTypeGenerator;
}

/**
 * Abstract base class representing a data type generator.
 */
export abstract interface GoldenDataTypes {
  /** Generates a single instance of this golden egg type based on value parameters */
  <T1 extends T>(value: T): Promise<GoldenEggDataBase>;

  // Factory method to create multiple instances (e.g., for batch processing or scaling)
  factory(count: number): GoldenDataTypeGenerator;
}

/**
 * Abstract base class representing a data type generator.
 */
export abstract interface GoldenDataTypes {
  /** Generates a single instance of this golden egg type based on value parameters */
  <T1 extends T>(value: T): Promise<GoldenEggDataBase>;

  // Factory method to create multiple instances (e.g., for batch processing or scaling)
  factory(count: number): GoldenDataTypeGenerator;
}

/**
 * Abstract base class representing a data type generator.
 */
export abstract interface GoldenDataTypes {
  /** Generates a single instance of this golden egg type based on value parameters */
  <T1 extends T>(value: T): Promise<GoldenEggDataBase>;

  // Factory method to create multiple instances (e.g., for batch processing or scaling)
  factory(count: number): GoldenDataTypeGenerator;
}

/**
 * Abstract base class representing a data type generator.
 */
export abstract interface GoldenDataTypes {
  /** Generates a single instance of this golden egg type based on value parameters */
  <T1 extends T>(value: T): Promise<GoldenEggDataBase>;

  // Factory method to create multiple instances (e.g., for batch processing or scaling)
  factory(count: number): GoldenDataTypeGenerator;
}

/**
 * Abstract base class representing a data type generator.
 */
export abstract interface GoldenDataTypes {
  /** Generates a single instance of this golden egg type based on value parameters */
  <T1 extends T>(value: T): Promise<GoldenEggDataBase>;

  // Factory method to create multiple instances (e.g., for batch processing or scaling)
  factory(count: number): GoldenDataTypeGenerator;
}

/**
 * Abstract base class representing a data type generator.
 */
export abstract interface GoldenDataTypes {
  /** Generates a single instance of this golden egg type based on value parameters */
  <T1 extends T>(value: T): Promise<GoldenEggDataBase>;

  // Factory method to create multiple instances (e.g., for batch processing or scaling)
  factory(count: number): GoldenDataTypeGenerator;
}

/**
 * Abstract base class representing a data type generator.
 */
export abstract interface GoldenDataTypes {
  /** Generates a single instance of this golden egg type based on value parameters */
  <T1 extends T>(value: T): Promise<GoldenEggDataBase>;
