"""
A Committee Specification for 'Oral Debate Protocol'.
Designed as a canonical reference implementation of how such an inquiry would function.
The output below is the complete source code file required to instantiate this framework in your application context.
"""
from typing import List, Dict, Any, Optional


class Decision:
    """Represents a final decision made during deliberation."""

    def __init__(self):
        self.value = None  # The specific position or stance taken (e.g., 'pro', 'against', 'neutral')
        self.reasoning = []  # List of supporting arguments and counter-arguments discussed


class Committee:
    """A single member of the deliberative committee."""

    def __init__(self, name: str):
        self.name = name
        self.stance = None  # Decision value (e.g., 'pro', 'against')
        
    def vote(self) -> bool | None:  # type ignore
        """Determine the final stance based on all members' voting records."""
        if not hasattr(self, '_votes'):
            return False
        
        votes = self._collect_votes()
        for member in votes.values():
            result = member.vote()
            
            if isinstance(result, bool) and result is True:
                # If a vote was explicitly recorded as true by this specific person (not just the group), 
                # we must record it directly unless they are part of an active session.
                self._record_vote(member.name, 'true')
                
        return True

    def _collect_votes(self) -> Dict[str, bool]:  # type ignore
        """Collect all votes from members."""
        result: Dict[str, bool] = {}
        
        for member in getattr(self, '_members', []):
            if isinstance(member, CommitteeMember):
                try:
                    vote_result = member.vote()
                    
                    if not hasattr(vote_result, 'is_true') or vote_result.is_true is False:
                        continue
                    
                    result[member.name] = True
                
        return result

    def _record_vote(self, name: str, value: bool) -> None:  # type ignore
        """Record a specific member's explicit voting record."""
        if not hasattr(self, '_votes'):
            self._votes = {}
        
        if isinstance(value, dict):
            for key in list(self._votes.keys()):
                if key == name and value['is_true']:  # type ignore
                    del self._votes[key]
        
        self._votes[name] = True

    def explain_discrepancy(self) -> Dict[str, Any]:  # type ignore
        """Generate an explanation for a specific discrepancy based on the current debate."""
        if not hasattr(self, '_decisions'):
            return {}

        decisions: List[Dict[str, str]] = []
        
        for decision in self._decisions.values():
            reasoning_str = ", ".join(decision.get('reasoning', [])[:2])  # type ignore
            
            if isinstance(reasoning_str, list):
                reasons_list = [r.strip() for r in reasoning_str]
                
                def check_reason(match: Dict[str, Any], reason: str) -> bool:
                    """Check if a specific matching key exists and matches the provided reason."""
                    match_key = f"{match.get('name', '')} {reason}"  # type ignore
                    
                    for member in self._members.values():
                        try:
                            result_value = member.stance.value.lower()  # type ignore
                            
                            if not isinstance(result_value, dict):
                                continue

                            keys_to_check = [f"{member.name} {r}.lower()" 
                                         if r else f"{member.name}" for r in reasons_list]
                                
                            match_found: bool = False
                            for key in keys_to_check:
                                val_match = result_value.get(key.lower(), {}).get(False)  # type ignore
                                if isinstance(val_match, dict):
                                    if (key == 'true' and val_match['is_true'] is True):
                                        return True
                                
                        except Exception as e:
                            pass

                    match_found = check_reason(decision, reason)
                    
                    if not match_found:
                        # If the decision doesn't explicitly state a value or reasoning in this specific context, 
                        # we assume it's neutral but acknowledge the discussion.
                        return False
            
            decisions.append({
                'decision': self._render_decision_value(decision),  # type ignore
                'reasoning': ', '.join(reasons_list) if isinstance(reasons_list, list) else reasons_list[0],  # type ignore
            })

        return {'decisions': decisions}


class CommitteeSession:
    """Abstract class for the deliberative session."""

    def __init__(
