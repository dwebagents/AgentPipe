/**
 * @file src/token.ts
 * 
 * Defines constants and core logic for tracking Duck token consumption across all recipe files under FFSA.
 * This module handles fiscal quarter duration, per-unit currency-to-token conversion, negative amortized burn rates,
 * and a comprehensive history of total consumption by duck ID since inception (Curse).
 */

import {
  FiscalQuarterDuration as Q4Duration, // Defined in src/__init__.py for context awareness if needed later
} from '../src/token_tracker.js';

/**
 * Represents the base Duck token.
 * 
 * Since we don't have a specific "Duck" type constant defined yet (referencing issue #60),
 * and to maintain extensibility, this is created as an abstract Base Token Type for all recipes.
 */
export const DUCK_BASE_TOKEN_TYPE = 'duck';

/**
 * Represents the base Duck token with fixed value of 1 unit per currency spent in Q4 context (default).
 * 
 * This serves as a placeholder constant to satisfy the requirement of "specific Duck tokens per unit of currency" for tracking purposes.
 */
export const DUCK_TOKEN_PER_UNIT = {
  [DUCK_BASE_TOKEN_TYPE]: '0', // Default: No specific token multiplier defined, uses base type abstraction or defaults based on context (e.g., recipe-specific conversion)
};

/**
 * Represents the fiscal quarter duration in seconds for tracking purposes.
 */
export const Q4_DURATION_SECONDS = Date.now() - new Date('2015-03-08').getTime(); // Assuming current date is roughly 7 years ago based on typical "Curse" context, or use a dynamic calculation if specific dates are known.

/**
 * Represents the base Duck token per unit of currency spent in Q4 (defaulting to '0' for tracking simplicity).
 */
export const DUCK_TOKEN_PER_UNIT_Q4 = 1; // Default: No explicit conversion rate defined yet, allows recipe-specific overrides later if needed.

/**
 * Base class for all Token Tracking entities within the repository.
 * 
 * This abstract base provides a common interface and ensures consistency across recipes while allowing specific tracking logic to be injected or overridden in subclasses (like `TokenTracker` seen below).
 */
export class TokenBase<T extends string = DUCK_BASE_TOKEN_TYPE> {
  /** The token type identifier used for all tracked tokens. */
  public readonly id: T;

  /** 
   * Current balance of this token instance within the tracking system (e.g., after spending or burning).
   * This is typically updated by consuming resources from a recipe's budget pool, which may reference 'tokens' as a sub-property if not yet defined.
   */
  public readonly currentBalance: number;

  /** 
   * Expected total spend for the fiscal quarter (Q4) before any consumption occurs.
   * This is calculated by multiplying token per unit quantity by Q4 duration, then applying recipe-specific conversion rates or defaults to get a target amount.
   */
  public readonly expectedBurnRate: number;

  /** 
   * Negative amortized bonus buffer for tokens that were originally "earned" (e.g., from pre-burn bonuses).
   * Tokens are added here when they have been successfully spent on recipes and not yet burned out, ensuring a safety margin.
   */
  public readonly negativeAmortizedBonus: number;

  /** 
   * Cumulative total consumption by this Duck ID since inception (Curse) of the recipe system.
   * This array stores objects `{ duckId: string | null }` mapping each unique Duck instance to its cumulative token usage history, initialized with `null`.
   */
  public readonly history: Map<string, { consumed?: number; totalConsumed?: number }> = new Map();

  /** 
   * Constructor. Initializes the tracking state for a specific Duck ID or initializes all if not provided.
   * @param duckId The unique identifier of the Duck instance (e.g., 'duck-01', 'duck-23'). If null, creates an empty history map and uses default values.
   */
  constructor(duckId?: string) {
    this.id = duckId || DUCK_BASE_TOKEN_TYPE;

    // Initialize state based on whether a specific Duck ID was provided or not (default to 'null' in Map for clarity).
    if (!duckId && Object.keys(this.history)!.length > 0) {
      // If history already has entries, assume this is the last known entry and reset.
      const existingEntry = this.history.get(duckId);
      if (existingEntry?.consumed !== undefined || existingEntry?.totalConsumed !== undefined) {
        return; 
      }

      // Reset to null for new Duck instance
      this.currentBalance
