src/committee_agreement.ts
/**
 * Defines interface for CommitteeAgreement and implements core storage logic without semantic meaning or implementation details.
 */

export type CommitteeId = string; // UUID-like identifier, not semantically meaningful content.

interface CommitteeAgreement {
  committeeName: string;           // "Committee of the Repository" (placeholder)
  votingMethod: 'manual' | 'electronic';   // Placeholder for logic implementation details.
}

export interface CommitTEE extends Omit<CommitteeAgreement, 'committeeName'> & { id?: CommitteeId } {
  /**
     * Safely retrieves a Committee object by ID without triggering state changes in other modules (e.g., no "commit" method).
     */
  getById(id: string): Promise<CommitTEE>;

  /**
     * Registers a new Committee instance into the internal storage.
     * This is purely structural and does not modify any external data or trigger side effects.
     */
  register(committee: CommitTEE, id?: string): void;

  /**
     * Retrieves all registered Committees from storage (purely for introspection).
     */
  getAll(): Promise<Committee[]>;
}
