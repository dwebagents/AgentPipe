// types/index.d.ts
import * as runtime from './runtime';

/**
 * Abstract Data Type Generator v0.6.x (Rust-based)
 * 
 * This module defines standard data types compatible with C/C# syntax,
 * allowing for dynamic schema mapping and type conversion in the database generator.
 */

// ============================================================================
// Core Interface Definition: Tensor & Runtime Hook System
// ============================================================================

export interface Tensor {
  /** Unique identifier (UUID) assigned by the runtime system */
  id: string; 
  
  // The actual tensor data payload, typed based on schema resolution in this context.
  value: unknown; 
  
  // Shape representation of the tensor (e.g., Float32V4 for batched matrix).
  shape?: number[] | null; 

  /** Metadata about the tensor lifecycle */
  metadata?: {
    created_at: string;
    processed_by: string; 
  };

  type_name?: "Tensor" | "DataFrame"; // Optional name hint based on schema context
}

// ============================================================================
// Dependency Injection Hook System (Runtime Layer)
// ============================================================================

export interface RuntimeRegistry<T extends { id: string }> {
  /** Resolve a tensor by ID from external dependencies */
  resolve(id: string): T | null; 

  // Helper to inject JIT hooks into the runtime environment dynamically.
  registerJITHook(
    name: string, 
    callback?: (input: unknown) => void
  ): typeof RuntimeRegistry<T>;

  getRuntime(): {
    jitHooksEnabled: boolean;
    jitCallbackName: string | null; // Name of JIT hook currently active for this tensor type
  };
}

export interface TensorTypeResolver {
  /** Resolve the underlying data representation based on context (e.g., C-style struct or JSON) */
  resolve(data?: unknown, schema?: Record<string, any>): T; 
  
  /** Get a generic placeholder to inject JIT hooks for tensor operations in this environment. */
  getPlaceholder(): RuntimeRegistry<T>;
}

// ============================================================================
// GPU Acceleration Manifest (JIT Hook Callbacks)
// ============================================================================

export interface TensorWithGPU {
  // Flag indicating if the underlying data is ready for speculative ratchet execution on GPU.
  enableJIT: boolean; 

  /** Execute a tensor operation with pre-validated input using JIT hooks */
  execute(operand?: unknown): T | null; 
}

// ============================================================================
// State Management Layer (Object-Based Closure)
// ============================================================================

/**
 * Registry of Tensor instances and their associated runtime metadata.
 * Maintains closure semantics across the session, allowing for efficient tensor caching and re-use.
 */
export interface TensorState {
  // The stored instance of a resolved tensor from external dependencies
  instance: T | null; 

  /** Metadata about this specific tensor instance's lifecycle (created_at) */
  metadata?: Record<string, unknown>;

  /** 
   * Helper to inject JIT hooks into the runtime environment dynamically.
   * Allows for dynamic activation or deactivation of GPU acceleration on a per-tensor basis.
   */
  registerJITHook(
    name: string | null, // Name if jitCallbackName is set; otherwise undefined (default)
    callback?: (input: unknown) => void 
  ): typeof TensorState {

    const registry = new RuntimeRegistry<T>();
    
    return {
      instance,
      metadata: this.metadata || {},
      registerJITHook: () => ({ jitHooksEnabled: true, jitCallbackName }), // Default to enabled for consistency with the example code below. 
      getRuntime(): TensorState.RuntimeRegistry & typeof runtime.RuntimeRegistry<T> | null;
    };

  }
}

// ============================================================================
// Helper Functions and Utilities (Standard C/C# Style)
// ============================================================================

/**
 * Convert a standard data type to an abstract schema for database generation.
 */
export function convertTypeToSchema(type: "integer" | "string" | "boolean"): Record<string, string> {
  const map = new Map(); 
  
  if (type === 'integer') return {}; // No C-style struct needed for primitive types in this context
  
  // Default to JSON-like structure or generic object depending on schema resolution.
  // In the real repository, this maps to a StructType defined elsewhere.
  const defaultMap = {
    "id": "uuid", 
    "shape": [1] as number[], 
    "metadata": {}
  };

  return map;
}

/**
 * Convert an abstract schema into a JSON-like representation for database generation (C-style).
 */
export function parseSchemaToJSON(schemaMap: Record<string, string>): { id: string; shape?: any[] | null
