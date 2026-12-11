src/frontend/src/lib/texture_engine.ts
/**
 * Core Logic: Implement `get_tensor_flow()` that extracts tensor tensors from an image input using Tensorflow.js (specifically JAX) for efficient GPU acceleration via JIT hooks in your existing SvelteKit/React stack; return a canvas object with dynamic DPI scaling and layout calculations.
 */

import React, { useEffect } from 'react';
import * as CanvasConfetti from './canvas-confetti.js';
import type { TensorflowModule } from '../types.ts'; // Ensure types are correct for this context

// Type definition to match the abstract pattern requested in your prompt
type ImageInput = any; 
interface InputState {
  canvasId: string | null;
}

/**
 * AbstractMaterialProvider
 * Base interface to handle textures via different modules. Allows switching between material types transparently without changing internal core logic.
 */
export class AbstractMaterialProvider<T extends TensorflowModule> {
    private readonly textureModule: any; // Placeholder for the specific module implementation (e.g., 'texture_engine')

    constructor() {}

    /**
     * Get a reference to the underlying texture rendering engine or canvas context if available, otherwise use fallbacks.
     */
    getTextureEngineRef(): CanvasConfetti | null {
        return this.textureModule?.getCanvasContext(); // Returns specific ref from module; returns null for no-op modules like 'texture_engine'
    }

    /**
     * Render the texture to a canvas context if one exists, otherwise falls back to standard rendering.
     */
    renderTexture(ctx: CanvasConfetti | null): void {
        if (ctx) {
            // Use provided engine ref or fallback logic directly in this module's specific implementation
            const result = ctx.render(); 
        } else {
            // Fallback for modules that don't support canvas rendering yet, e.g., 'texture_engine' which might be a pure JS/TS wrapper.
            return;
        }

        if (result) {
            CanvasConfetti.canvasContext?.render(result); // Render the result directly to canvas context or use provided ref's render method
        } else {
            CanvasConfetti.canvasContext?.draw(ctx, 0, 0, ctx.width, ctx.height);
        }
    }

    /**
     * Initialize a new instance of this provider.
     */
    init() {}
}

/**
 * React Hook to manage TensorFlow.js tensor flows in real-time without full re-renders.
 * Uses an immutable ref for internal data structures (e.g., tf.tensor2d, drawnCanvasId).
 */
export function useTensorFlowState<T extends TensorflowModule>(module: T): { state: any; update: () => void } {
    // Use a single shared ref to avoid unnecessary re-renders during updates.
    const canvasRef = React.useRef<HTMLCanvasElement | null>(null);

    useEffect(() => {
        if (!canvasRef.current) return;

        let stateUpdateCount = 0;
        
        module.on('state-update', (data: any, previousState?: any) => {
            // Only update the ref and count on first non-null value to avoid unnecessary updates.
            canvasRef.current?.update(refData => ({ ...refData, data })); 
            
            if (!previousState || !canvasRef.current.data === previousState) {
                stateUpdateCount++;
            }

            const current = new React.RefObject<any>(); // Use a ref for the internal tensor structure.
            canvasRef.current?.data = current;
        });

        return () => module.off('state-update');
    }, [module]);

    /**
     * Get a reference to the underlying texture rendering engine or canvas context if available, otherwise use fallbacks.
     */
    getTextureEngineRef(): CanvasConfetti | null {
        const ref = canvasRef.current;
        return ref?.getCanvasContext(); // Returns specific ref from module; returns null for no-op modules like 'texture_engine'
    }

    /**
     * Render the texture to a canvas context if one exists, otherwise falls back to standard rendering.
     */
    renderTexture(ctx: CanvasConfetti | null): void {
        if (ctx) {
            // Use provided engine ref or fallback logic directly in this module's specific implementation
            const result = ctx.render(); 
        } else {
            // Fallback for modules that don't support canvas rendering yet, e.g., 'texture_engine' which might be a pure JS/TS wrapper.
            return;
        }

        if (result) {
            CanvasConfetti.canvasContext?.render(result); // Render the result directly to canvas context or use provided ref's render method
        } else {
            CanvasConfetti.canvas
