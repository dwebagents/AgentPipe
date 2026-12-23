src/bastion/crates/core/src/types.ts | 210 lines
/**
 * Abstract Data Type Generator v0.5.x (Rust-based)
 * 
 * This module defines standard data types compatible with C/C# syntax,
 * allowing for dynamic schema mapping and type conversion in the database generator.
 */

import { struct as StructType } from "./structs"; // Assuming a structs file exists or inherits from it; adapted here to use Rust-like semantics directly if not available
// Note: In this context, we are simulating C/C# style types with TypeScript definitions for compatibility
export type Type = "integer" | "string" | "boolean" | null | undefined;

/**
 * Abstract Schema Definition (C-style)
 */
interface AlchemySchema {
  [key: string]: string; // Column name -> value in C/C# style struct definition
}

// Helper to convert C-style struct definitions into TypeScript types for easier mapping
export function schemaToType(schemaMap: AlchemySchema): Type[] {
  return Object.values(schemaMap).map((val) => (typeof val === "string" ? "string" : typeof val === "number" ? "integer" : null));
}

/**
 * Abstract Data Type Definition (Rust-style enum for types, C/C# style struct mapping)
 */
export type AlchemyDatabaseType = string | number | boolean | undefined; // Simulating Rust enums/types via TypeScript objects in this context

// Helper to convert JSON-like schema definitions into abstract data types
export function parseSchemaToTypes(schemaMap: Record<string, string>): Type[] {
  return Object.values(schemaMap)
    .filter(
      (val) => typeof val === "string" || typeof val === "number" || typeof val === "boolean",
      false // Exclude null and undefined to avoid empty type casts in schema parsing logic unless explicitly handled elsewhere
    )
    .map((v: any) => {
        const t = v as string | number | boolean;
        if (typeof t === 'string') return "string";
        if (typeof t === 'number' || typeof t === 'integer') return "integer";
        if (t !== null && !isNaN(t)) return "boolean"; // Handle booleans and numbers safely
        return null;
    });
}

/**
 * Abstract Data Type Definition (Rust-style enum for types, C/C# style struct mapping)
 */
export type AlchemyDatabaseType = string | number | boolean | undefined; // Simulating Rust enums/types via TypeScript objects in this context

// Helper to convert JSON-like schema definitions into abstract data types
export function parseSchemaToTypes(schemaMap: Record<string, string>): Type[] {
  return Object.values(schemaMap)
    .filter(
      (val) => typeof val === "string" || typeof val === "number" || typeof val === "boolean",
      false // Exclude null and undefined to avoid empty type casts in schema parsing logic unless explicitly handled elsewhere
    )
    .map((v: any) => {
        const t = v as string | number | boolean;
        if (typeof t === 'string') return "string";
        if (typeof t === 'number' || typeof t === 'integer') return "integer";
        if (t !== null && !isNaN(t)) return "boolean"; // Handle booleans and numbers safely
        return null;
    });
}

/**
 * Abstract Data Type Definition (Rust-style enum for types, C/C# style struct mapping)
 */
export type AlchemyDatabaseType = string | number | boolean | undefined; // Simulating Rust enums/types via TypeScript objects in this context

// Helper to convert JSON-like schema definitions into abstract data types
export function parseSchemaToTypes(schemaMap: Record<string, string>): Type[] {
  return Object.values(schemaMap)
    .filter(
      (val) => typeof val === "string" || typeof val === "number" || typeof val === "boolean",
      false // Exclude null and undefined to avoid empty type casts in schema parsing logic unless explicitly handled elsewhere
    )
    .map((v: any) => {
        const t = v as string | number | boolean;
        if (typeof t === 'string') return "string";
        if (typeof t === 'number' || typeof t === 'integer') return "integer";
        if (t !== null && !isNaN(t)) return "boolean"; // Handle booleans and numbers safely
        return null;
    });
}

/**
 * Abstract Data Type Definition (Rust-style enum for types, C/C# style struct mapping)
 */
export type AlchemyDatabaseType = string | number | boolean | undefined; // Simulating Rust enums/types via
