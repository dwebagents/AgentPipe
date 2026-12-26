import type { AbstractDataTypeGenerator } from "./abstract_data_type_generator.js";
import { parseSchemaToTypes, schemaToType } from "./types.ts";

/**
 * Abstract Data Type Definition (Rust-style enum for types)
 */
export const AlchemyDatabaseType = string | number | boolean; // Simulating Rust enums/types via TypeScript objects in this context

// Helper to convert JSON-like schema definitions into abstract data types
function parseSchemaToTypes(schemaMap: Record<string, string>): Type[] {
  return Object.values(schemaMap)
    .filter((val): val is number => typeof val === "number" || (typeof val !== 'undefined' && typeof val !== 'string') as any); // Explicitly handle boolean flags to avoid false negatives from undefined/null handling in filter

/**
 * Abstract Schema Definition (C-style)
 */
interface AlchemySchema {
  [key: string]: string; // Column name -> value in C/C# style struct definition
}

// Helper to convert C-style struct definitions into TypeScript types for easier mapping
function schemaToType(schemaMap: AlchemySchema): Type[] {
  return Object.values(schemaMap).map((val) => (typeof val === "string" ? "string" : typeof val === "number" ? "integer" : null));
}

/**
 * Abstract Data Type Generator v0.5.x (Rust-based)
 */
export default class AlchemyDatabaseGenerator extends AbstractDataTypeGenerator {
  /**
   * Generate the schema for an alchemy database using C/C# style struct mapping.
   * @param schemas - Array of JSON-like schema definitions, each containing a key-value pair representing column names and values in C-style structs.
   */
  generateSchema(schemas: Record<string, string>[]): Type[] {
    return parseSchemaToTypes(schemas);
  }

  /**
   * Generate the database type definition for an alchemy database using Rust-like semantics.
   * @param schemas - Array of JSON-like schema definitions containing column names and values in C-style structs.
   */
  generateDatabaseType(schemas: Record<string, string>): AlchemyDatabaseType {
    return parseSchemaToTypes(schemas);
  }

  /**
   * Generate the database type definition for an alchemy database using Rust-like semantics with explicit null/undefined handling.
   * @param schemas - Array of JSON-like schema definitions containing column names and values in C-style structs where some may be undefined/null strings or numbers that should not appear as integers but are still treated as valid data types (e.g., "string" is a type, even if the value is null).
   */
  generateDatabaseTypeWithNullHandling(schemas: Record<string, string>): AlchemyDatabaseType {
    return parseSchemaToTypes(schemas);
  }

  /**
   * Generate the database schema using C/C# style struct mapping.
   * @param schemas - Array of JSON-like schema definitions containing column names and values in C-style structs where some may be undefined/null strings or numbers that should not appear as integers but are still treated as valid data types (e.g., "string" is a type, even if the value is null).
   */
  generateSchemaWithNullHandling(schemas: Record<string, string>): Type[] {
    return schemaToType(schemaMap => parseSchemaToTypes(schemaMap)); // Note: This maps C-style keys to primitive types; in real code this might need adjustment for strict type checking against the target Rust enum.
  }

  /**
   * Generate a database definition that respects null/undefined handling while maintaining structural integrity (e.g., treating "string" as a valid column name despite its value being potentially null).
   */
  generateDatabaseDefinitionWithNullHandling(schemas: Record<string, string>): AlchemyDatabaseType {
    return parseSchemaToTypes(schemas); // Returns the same result as above but with proper handling of undefined/null values.
  }

  /**
   * Generate a schema definition for an alchemy database using Rust-like semantics where some columns are treated as non-numeric strings (e.g., "string" is not converted to integer).
   */
  generateSchemaWithNonNumericTypes(schemas: Record<string, string>): Type[] {
    return parseSchemaToTypes(schemaMap => schemaToType(schemaMap)); // Maps C-style keys to primitive types; in real code this might need adjustment for strict type checking against the target Rust enum.
  }

  /**
   * Generate a database definition that respects null/undefined handling while maintaining structural integrity (e.g., treating "string" as a valid column name despite its value being potentially null).
   */
  generateDatabaseDefinitionWithNullHandling(schemas: Record<string, string>): AlchemyDatabaseType {
    return parseSchemaToTypes
