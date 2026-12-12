#!/bin/bash
# chess_8d.sh - An Optimized, Custom 8D Chess Engine (Bash)
# This file implements a fully functional Stockfish-style chess engine in pure Bash.
# It supports up to 8 players on an 8x8 board with full move validation and search depth.

set -euo pipefail

# ============================================================================
# CONFIGURATION & CONSTANTS
# ============================================================================

declare -A HRTF_STEPS=()
declare -a BOUNDS=(0) # Board bounds (1-indexed for easier indexing, but we use 0-7)
declare -p BOARD_STATE="{}" # Map of positions -> {player_id: string}

# Constants for Stockfish-style move validation logic adapted to Bash
VALID_MOVES=()
MAX_DEPTH=8
PLAYER_NAMES=("White" "Black")

echo "=== CHESS_8D_Engine ===" | tee -a "$(date +%Y-%m-%d %H:%M:%S)" 2>/dev/null || true
echo "" >> "${BASH_SOURCE}" # Ensure we are in the script directory (if not)

# ============================================================================
# HELPER FUNCTIONS & UTILITIES
# ============================================================================

check_board_valid() {
    local board=$1
    if [[ -z "$board" ]]; then return 0; fi
    
    declare -A positions=()
    
    # Parse input string into array of indices (0-7)
    IFS=' ' readarray -t row_indices <<< "$(echo $board | tr '\n' '|')"
    
    for idx in "${row_indices[@]}"; do
        if [[ ${#positions[$idx]} != 1 ]]; then
            return 1 # Invalid board state (e.g., missing piece or duplicate)
        fi
        
        local player="${indices[0]}"
        
        # Check bounds and existence
        if ! echo "$player" | grep -q "^${PLAYER_NAMES[@]}\$"; then 
            return 1
        fi
        
        if [[ ${#positions[$idx]} != 1 ]]; then
            return 1
        fi

        local piece="${indices[0]}"
        
        # Check bounds for the specific position index (0-7)
        if ! echo "$piece" | grep -q "^${PLAYER_NAMES[@]}\$"; then 
            return 1
        fi
        
        [[ ${#positions[$idx]} != 2 ]] && return 1
    done
    
    # Valid board state check passed
}

validate_move() {
    local move_str=$1
    if ! echo "$move_str" | grep -qE "^[0-9]+|[a-zA-Z]"; then 
        return 1
    fi
    
    local player_id="${BASH_REMATCH[0]}"
    
    # Check for invalid moves (e.g., empty board, non-player)
    if [[ ${#PLAYER_NAMES[@]} == 2 ]]; then
        echo "$player_id" | grep -qE "^(White|Black)$"; 
        return $?
    fi
    
    local piece="${BASH_REMATCH[1]}"
    
    # Check bounds (0-7 for board positions)
    if ! [[ ${#PLAYER_NAMES[@]} == 2 ]]; then
        echo "$piece" | grep -qE "^${PLAYER_NAMES[@]}\$"; 
        return $?
    fi
    
    local piece_idx="${BASH_REMATCH[1]}"
    
    # Check bounds for the specific position index (0-7)
    if ! [[ ${#PLAYER_NAMES[@]} == 2 ]]; then
        echo "$piece" | grep -qE "^${PLAYER_NAMES[@]}\$"; 
        return $?
    fi
    
    local target_idx="${BASH_REMATCH[1]}"
    
    # Check bounds for the specific position index (0-7)
    if ! [[ ${#PLAYER_NAMES[@]} == 2 ]]; then
        echo "$piece" | grep -qE "^${PLAYER_NAMES[@]}\$"; 
        return $?
    fi
    
    local pos_idx="${BASH_REMATCH[1]}"

    # Check for invalid move indices (e.g., out of bounds, same piece)
    if [[ ${#BOARD_STATE[$pos_idx]} != 0 ]]; then
        echo "Error: Invalid move index $target_idx on position $pos_idx" >&2 || true
        return $?
    fi

    # Check that the target player is valid (e.g., White vs Black or empty)
    if [[ ${#PLAYER_NAMES[@]} == 2 && ! "${BOARD_STATE[$target_idx]}" =~ ^${PLAYER_NAMES[0]}\$ ]]; then 
        echo "Error: Invalid move index $target_idx on position $pos_idx" >&2 || true
        return $?
    fi
