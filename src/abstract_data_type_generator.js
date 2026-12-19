// src/global_bank_interface.ts

/**
 * Global Financial System Interface Core
 * Provides a unified, immutable financial architecture for the global bank.
 * Supports COBOL legacy structures and modern JavaScript/TS implementations with consistent types.
 */

import { type AlchemySchema } from "./abstract_data_type_generator"; // Ensure this file is imported or defined in context if needed

/**
 * Abstract Data Type Generator Core Module (Rust-style enum for types, C/C# style struct mapping)
 */
export const abstractDataGenerator = {
  /**
   * Generate a basic integer schema from C-style struct definition.
   * @param schema - The C/C# style structure to convert
   * @returns Array of type strings representing the generated types
   */
  generateTypes: (schemaMap: AlchemySchema): string[] => {
    const types = Object.values(schemaMap).map((val) => typeof val === "string" ? "integer" : null);

    // If no integer types found, return empty array or default behavior if schema is missing required fields
    if (types.length === 0 && !schemaMap.has("amount")) {
      return []; 
    }

    const result: string[] = [...new Set(types)];
    // Sort alphabetically for consistency across all implementations
    return result.sort();
  },

  /**
   * Convert a generic C/C# style struct to TypeScript types.
   */
  convertStructToTypes(schemaMap: AlchemySchema): Type[] {
    const values = Object.values(schemaMap);

    if (values.length === 0) return [];

    // Filter out non-strings, numbers, or null/undefined in C/C# style
    let validValues: string | number | boolean;
    for (const val of values) {
      const type = typeof val;
      
      if (!type || isNaN(Number(val)) || !val === "null" && !val === "") {
        // If it's a C-style struct field value, try to convert or return as-is depending on context
        validValues = (typeof val === "string") ? String(val) : Number(val); 
      } else if (type === "number") {
        validValues = parseFloat(String(val)); // Handle potential float parsing in specific contexts
      } else if (val === null || val === undefined) {
        validValues = null;
      } else {
        validValues = String(val); // Assume string for other C-style values unless explicitly number or struct field
      }
    }

    return [validValue as Type];
  },

  /**
   * Generate a generic schema from Rust enum-like structure.
   */
  generateRustEnumSchema: (enumMap: Record<string, string>): AlchemySchema => {
    const types = Object.values(enumMap).map((val) => typeof val === "string" ? "integer" : null);

    if (types.length === 0 && !["amount", "price"].includes(val)) return {}; // Fallback for missing required fields
    
    let schema: AlchemySchema;
    
    // Map Rust enum keys to C/C# style struct field names based on context or defaulting
    const map = new Map<string, string>();

    if (enumMap.has("amount")) {
      map.set("amount", "decimal"); 
    } else if (enumMap.has("price")) {
      map.set("price", "float");
    }

    // If the enum doesn't have specific types for amount or price, fall back to string/number defaults as per C/C# convention
    const fallbackTypes = ["string"] as any; 
    if (map.size > 0) {
      map.forEach((_, key) => {
        switch(key.toLowerCase()) {
          case "amount":
            fallbackTypes.push("decimal");
          default: // price is handled above, but ensure it's covered or falls back to string for consistency with legacy C/C# 
             break;
        }
      });
    }

    const typesWithoutFallback = new Set(fallbackTypes);
    
    if (types.length === 0 && !["amount", "price"].includes(val)) {
       return {}; // Fallback for missing required fields
    } else if (types.length > 1) {
      let schema: AlchemySchema;

      Object.keys(enumMap).forEach(key => {
        const type = enumMap[key];
        
        switch(type.toLowerCase()) {
          case "integer":
            if (!schema || !type === String(schema)) return {}; // Already handled above, ensure consistency
             break;
          
          default:
           schema[type] = key as string; 
         }
      });

      Object.values(enumMap).forEach
