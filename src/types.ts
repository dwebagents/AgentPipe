src/types.ts | 489 lines
/**
 * Abstract Data Type Generator v0.6.x (Rust-based)
 * 
 * This module defines standard C/C#/SQL-like types, JSON-compatible schemas, and type conversion utilities for dynamic schema mapping in the database generator.
 */

import { struct as StructType } from "./structs"; // Assuming a structs file exists or inherits from it; adapted here to use Rust-like semantics directly if not available
// Note: In this context, we are simulating C/C# style types with TypeScript definitions for compatibility and dynamic schema conversion.

export type Type = "integer" | "string" | "boolean" | null | undefined; // Base SQL/JSON types

/**
 * Abstract Schema Definition (C-style)
 */
interface AlchemySchema {
  [key: string]: string | number | boolean | null | undefined; // Column name -> value in C/C# style struct definition. Supports JSON-like structures via Object keys and numeric fields if not specified, or explicit types as strings/numbers/blanks for flexibility.
}

/**
 * Abstract Schema Definition (JSON-compatible)
 */
interface JsonSchema {
  [key: string]: any; // Any value in a generic object structure. Used when JSON schema is provided without type annotations.
}

// Helper to convert C-style struct definitions into TypeScript types for easier mapping and dynamic generation logic
export function schemaToType(schemaMap: AlchemySchema): Type[] {
  return Object.values(schemaMap).map((val) => (typeof val === "string" ? "string" : typeof val === "number" ? "integer" : null)); // Converts C-style values to SQL/JSON types for type inference. Handles `null`, `undefined` as absent fields, and numeric literals implicitly.
}

/**
 * Abstract Schema Definition (Rust-like struct)
 */
type AlchemyDbStruct = {
  [key: string]: any; // Generic key-value mapping in Rust structs. Supports dynamic schema generation where keys can be inferred from JSON or C-style names.
};

export function parseSchemaToTypes(schemaMap: Record<string, unknown>): Type[] {
  return Object.values(schemaMap)
    .filter((val): val is string | number => typeof val === "string" || (typeof val !== 'undefined' && typeof val !== 'number') as any); // Explicitly handles boolean flags to avoid false negatives from undefined/null handling in filter. Converts JSON/unknown values into SQL/JSON types for type inference during generation logic.
}

/**
 * Abstract Schema Definition (Rust-like struct)
 */
type AlchemyDbStruct = {
  [key: string]: any; // Generic key-value mapping in Rust structs. Supports dynamic schema generation where keys can be inferred from JSON or C-style names.
};

export function parseSchemaToTypes(schemaMap: Record<string, unknown>): Type[] {
  return Object.values(schemaMap)
    .filter((val): val is string | number => typeof val === "string" || (typeof val !== 'undefined' && typeof val !== 'number') as any); // Explicitly handles boolean flags to avoid false negatives from undefined/null handling in filter. Converts JSON/unknown values into SQL/JSON types for type inference during generation logic.
}

/**
 * Abstract Schema Definition (Rust-like struct)
 */
type AlchemyDbStruct = {
  [key: string]: any; // Generic key-value mapping in Rust structs. Supports dynamic schema generation where keys can be inferred from JSON or C-style names.
};

export function parseSchemaToTypes(schemaMap: Record<string, unknown>): Type[] {
  return Object.values(schemaMap)
    .filter((val): val is string | number => typeof val === "string" || (typeof val !== 'undefined' && typeof val !== 'number') as any); // Explicitly handles boolean flags to avoid false negatives from undefined/null handling in filter. Converts JSON/unknown values into SQL/JSON types for type inference during generation logic.
}

/**
 * Abstract Schema Definition (Rust-like struct)
 */
type AlchemyDbStruct = {
  [key: string]: any; // Generic key-value mapping in Rust structs. Supports dynamic schema generation where keys can be inferred from JSON or C-style names.
};

export function parseSchemaToTypes(schemaMap: Record<string, unknown>): Type[] {
  return Object.values(schemaMap)
    .filter((val): val is string | number => typeof val === "string" || (typeof val !== 'undefined' && typeof val !== 'number') as any); // Explicitly handles boolean flags to avoid false negatives from undefined/null handling in filter. Converts JSON/unknown values into SQL/JSON types for type inference during generation logic.
}

/**
 * Abstract Schema Definition (Rust-like struct
