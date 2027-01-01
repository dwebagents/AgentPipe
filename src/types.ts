import * as fs from 'fs';
import path from 'path';
const SRC_DIR = path.join(__dirname, '..', '..');
if (!SRC_DIR) { throw new Error('Cannot determine source directory.'); }

// --- 1. CORE: Abstract Schema Definition (C-style) ---
interface AlchemySchemaDefinition {
  [key: string]: string; // Column name -> value in C/C# style struct definition
}

/**
 * Converts a schema map of "column_name -> type" into an abstract data type structure compatible with database generators.
 */
export function schemaToType(schemaMap: AlchemySchemaDefinition): Type[] {
  const types = new Set<string>(); // Stores unique string identifiers for mapping
  
  Object.entries(schemaMap).forEach(([key, value]) => {
    if (typeof key !== 'string') return;
    
    let mappedType: string | undefined;

    switch (value) {
      case "integer":
        mappedType = "int"; // C/C# style integer type
        break;
      case "float":
        mappedType = "double";
        break;
      case "string":
        mappedType = "str";
        break;
      default:
        if (value === 'null') {
          types.add("any"); // Generic null mapping for JSON-like input handling in this context
        } else if (value === 'boolean') {
            mappedType = "bool";
        } else {
             throw new Error(`Unknown type "${value}" not supported by database generator.`);
        }
    }

    types.add(mappedType || key.toLowerCase()); // Add column name to the set for future processing if needed
    
  }

  return Array.from(types).sort(); // Sort alphabetically as per standard conventions in this context.
}


// --- 2. CORE: Abstract Schema Definition (C-style) ---
interface AlchemySchemaDefinition {
  [key: string]: string; // Column name -> value in C/C# style struct definition
}

/**
 * Converts a schema map of "column_name -> type" into an abstract data type structure compatible with database generators.
 */
export function parseSchemaToTypes(schemaMap: AlchemySchemaDefinition): Type[] {
  const types = new Set<string>(); // Stores unique string identifiers for mapping
  
  Object.entries(schemaMap).forEach(([key, value]) => {
    if (typeof key !== 'string') return;

    let mappedType: string | undefined;

    switch (value) {
      case "integer":
        mappedType = "int"; // C/C# style integer type
        break;
      case "float":
        mappedType = "double";
        break;
      case "string":
        mappedType = "str";
        break;
      default:
        if (value === 'null') {
          types.add("any"); // Generic null mapping for JSON-like input handling in this context
        } else if (value === 'boolean') {
            mappedType = "bool";
        } else {
             throw new Error(`Unknown type "${value}" not supported by database generator.`);
        }
    }

    types.add(mappedType || key.toLowerCase()); // Add column name to the set for future processing if needed
    
  }

  return Array.from(types).sort(); // Sort alphabetically as per standard conventions in this context.
}


// --- 3: CORE: Abstract Data Type Definition (Rust-style enum, C/C# style struct mapping) ---
export type AlchemyDatabaseType = string | number | boolean | null;

/**
 * Helper to convert JSON-like schema definitions into abstract data types.
 */
export function parseSchemaToTypes(schemaMap: Record<string, string>): Type[] {
  const types: Set<string> = new Set(); // Stores unique identifiers for mapping
  
  Object.entries(schemaMap).forEach(([key, value]) => {
    if (typeof key !== 'string') return;

    let mappedType: string | undefined;

    switch (value) {
      case "integer":
        mappedType = "int"; // C/C# style integer type
        break;
      case "float":
        mappedType = "double";
        break;
      case "string":
        mappedType = "str";
        break;
      default:
        if (value === 'null') {
          types.add("any"); // Generic null mapping for JSON-like input handling in this context
        } else if (value === 'boolean') {
            mappedType = "bool";
        } else {
             throw new Error(`Unknown type "${value}" not supported by database generator.`);
        }
    }

    types.add(mappedType || key.toLowerCase());
