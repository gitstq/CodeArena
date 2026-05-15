"""AI integration service for CodeArena.

Provides optional AI-powered code review, hint generation, and error
explanation. Falls back to rule-based analysis when no AI API key
is configured.
"""

import re
from typing import Any, Dict, List, Optional

from server.config import settings


class AIService:
    """Service for AI-powered code assistance.

    When an AI API key is configured, it can call an OpenAI-compatible API
    for code review, hints, and explanations. When no key is available,
    it falls back to rule-based static analysis.
    """

    def __init__(self) -> None:
        """Initialize the AIService with configuration settings."""
        self.api_key = settings.AI_API_KEY
        self.api_base_url = settings.AI_API_BASE_URL
        self.model = settings.AI_MODEL
        self.enabled = settings.AI_ENABLED

    async def review_code(
        self,
        code: str,
        language: str,
        challenge_id: Optional[int] = None,
        challenge_context: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Review code and provide feedback.

        If AI is enabled, calls the AI API. Otherwise uses rule-based analysis.

        Args:
            code: The source code to review.
            language: Programming language.
            challenge_id: Optional challenge for context.
            challenge_context: Optional challenge data for targeted feedback.

        Returns:
            Dictionary with feedback, score, suggestions, is_ai_generated.
        """
        if self.enabled and self.api_key:
            return await self._ai_review(code, language, challenge_context)
        return self._rule_based_review(code, language, challenge_context)

    async def get_hint(
        self,
        challenge_id: int,
        hint_level: int = 1,
        code: Optional[str] = None,
        challenge_context: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Get a hint for a challenge.

        Args:
            challenge_id: The challenge to get a hint for.
            hint_level: Progressive hint level (1-3).
            code: Optional current code for context-aware hints.
            challenge_context: Optional challenge data.

        Returns:
            Dictionary with hint, hint_level, is_ai_generated.
        """
        if self.enabled and self.api_key:
            return await self._ai_hint(challenge_context, hint_level, code)
        return self._rule_based_hint(challenge_context, hint_level)

    async def explain_error(
        self,
        code: str,
        language: str,
        error: str,
        challenge_id: Optional[int] = None,
        challenge_context: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Explain an error in the code.

        Args:
            code: The source code that produced the error.
            language: Programming language.
            error: The error message.
            challenge_id: Optional challenge context.
            challenge_context: Optional challenge data.

        Returns:
            Dictionary with explanation, is_ai_generated.
        """
        if self.enabled and self.api_key:
            return await self._ai_explain(code, language, error, challenge_context)
        return self._rule_based_explain(code, language, error)

    # ------------------------------------------------------------------
    # AI-powered methods (require API key)
    # ------------------------------------------------------------------

    async def _ai_review(
        self,
        code: str,
        language: str,
        challenge_context: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Call AI API for code review.

        Args:
            code: Source code to review.
            language: Programming language.
            challenge_context: Optional challenge data.

        Returns:
            Review result dictionary.
        """
        try:
            import httpx

            prompt = self._build_review_prompt(code, language, challenge_context)

            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(
                    f"{self.api_base_url}/chat/completions",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json",
                    },
                    json={
                        "model": self.model,
                        "messages": [
                            {
                                "role": "system",
                                "content": "You are a helpful coding mentor. Review the code and provide "
                                "constructive feedback. Be concise and specific.",
                            },
                            {"role": "user", "content": prompt},
                        ],
                        "max_tokens": 1000,
                        "temperature": 0.7,
                    },
                )

                if response.status_code == 200:
                    data = response.json()
                    feedback = data["choices"][0]["message"]["content"]
                    return {
                        "feedback": feedback,
                        "score": self._estimate_score_from_feedback(feedback),
                        "suggestions": self._extract_suggestions(feedback),
                        "is_ai_generated": True,
                    }
                else:
                    return self._rule_based_review(code, language, challenge_context)

        except Exception:
            return self._rule_based_review(code, language, challenge_context)

    async def _ai_hint(
        self,
        challenge_context: Optional[Dict[str, Any]],
        hint_level: int,
        code: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Call AI API for hint generation.

        Args:
            challenge_context: Challenge data.
            hint_level: Hint level (1-3).
            code: Optional current code.

        Returns:
            Hint result dictionary.
        """
        try:
            import httpx

            title = challenge_context.get("title", "Unknown") if challenge_context else "Unknown"
            description = challenge_context.get("description", "") if challenge_context else ""
            hints = challenge_context.get("hints", []) if challenge_context else []

            # If we have built-in hints at this level, use them
            if hints and hint_level <= len(hints):
                return {
                    "hint": hints[hint_level - 1],
                    "hint_level": hint_level,
                    "is_ai_generated": False,
                }

            prompt = (
                f"Challenge: {title}\n"
                f"Description: {description}\n"
                f"Provide a level {hint_level} hint (1=subtle, 2=moderate, 3=detailed). "
                f"Be concise."
            )
            if code:
                prompt += f"\n\nCurrent code:\n```\n{code}\n```"

            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(
                    f"{self.api_base_url}/chat/completions",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json",
                    },
                    json={
                        "model": self.model,
                        "messages": [
                            {
                                "role": "system",
                                "content": "You are a coding tutor. Provide helpful hints.",
                            },
                            {"role": "user", "content": prompt},
                        ],
                        "max_tokens": 300,
                        "temperature": 0.7,
                    },
                )

                if response.status_code == 200:
                    data = response.json()
                    hint = data["choices"][0]["message"]["content"]
                    return {
                        "hint": hint,
                        "hint_level": hint_level,
                        "is_ai_generated": True,
                    }

            return self._rule_based_hint(challenge_context, hint_level)

        except Exception:
            return self._rule_based_hint(challenge_context, hint_level)

    async def _ai_explain(
        self,
        code: str,
        language: str,
        error: str,
        challenge_context: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Call AI API for error explanation.

        Args:
            code: Source code with error.
            language: Programming language.
            error: Error message.
            challenge_context: Optional challenge data.

        Returns:
            Explanation result dictionary.
        """
        try:
            import httpx

            prompt = (
                f"Language: {language}\n"
                f"Error: {error}\n"
                f"Code:\n```\n{code}\n```\n"
                f"Explain what went wrong and how to fix it. Be concise."
            )

            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(
                    f"{self.api_base_url}/chat/completions",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json",
                    },
                    json={
                        "model": self.model,
                        "messages": [
                            {
                                "role": "system",
                                "content": "You are a helpful coding tutor. Explain errors clearly.",
                            },
                            {"role": "user", "content": prompt},
                        ],
                        "max_tokens": 500,
                        "temperature": 0.7,
                    },
                )

                if response.status_code == 200:
                    data = response.json()
                    explanation = data["choices"][0]["message"]["content"]
                    return {
                        "explanation": explanation,
                        "is_ai_generated": True,
                    }

            return self._rule_based_explain(code, language, error)

        except Exception:
            return self._rule_based_explain(code, language, error)

    # ------------------------------------------------------------------
    # Rule-based fallback methods
    # ------------------------------------------------------------------

    def _rule_based_review(
        self,
        code: str,
        language: str,
        challenge_context: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Perform rule-based code review without AI.

        Checks code style, complexity hints, and common patterns.

        Args:
            code: Source code to review.
            language: Programming language.
            challenge_context: Optional challenge data.

        Returns:
            Review result dictionary.
        """
        suggestions: List[str] = []
        score = 70  # Base score

        lines = code.strip().split("\n")
        line_count = len(lines)

        # Check for docstrings / comments
        if language == "python":
            if not any('"""' in line or "'''" in line for line in lines[:5]):
                suggestions.append("Consider adding a docstring to explain the function's purpose.")
                score -= 5

        # Check code length
        if line_count > 50:
            suggestions.append("The function is quite long. Consider breaking it into smaller helper functions.")
            score -= 10
        elif line_count < 3:
            suggestions.append("The implementation seems very short. Make sure all edge cases are handled.")
            score -= 5

        # Check for pass statement (unimplemented)
        if "pass" in code and line_count <= 5:
            suggestions.append("The function appears to be unimplemented (contains 'pass').")
            score -= 30

        # Check for hardcoded values
        if re.search(r'\b\d{4,}\b', code):
            suggestions.append("Consider using named constants instead of hardcoded magic numbers.")

        # Check for nested loops (complexity)
        nested_loops = self._count_nested_loops(code, language)
        if nested_loops >= 3:
            suggestions.append(
                f"Detected {nested_loops} levels of nested loops. "
                "Consider if there's a more efficient approach."
            )
            score -= 15
        elif nested_loops == 2:
            suggestions.append("There are nested loops. This may be O(n^2) - consider optimizing if possible.")
            score -= 5

        # Check for print statements (debugging)
        if re.search(r'\bprint\s*\(', code):
            suggestions.append("Remove print statements used for debugging before submitting.")

        # Check for common anti-patterns
        if language == "python":
            if "import *" in code:
                suggestions.append("Avoid wildcard imports. Import specific names for clarity.")
                score -= 5
            if re.search(r'except\s*:', code):
                suggestions.append("Avoid bare 'except' clauses. Specify the exception type.")
                score -= 5
            if "list(" in code and "dict(" in code and "set(" in code:
                pass  # Using multiple data structures is fine
            # Check for mutable default arguments
            if re.search(r'def\s+\w+\s*\([^)]*=\s*\[', code):
                suggestions.append("Avoid mutable default arguments in function definitions.")
                score -= 10

        elif language == "javascript":
            if "var " in code:
                suggestions.append("Use 'const' or 'let' instead of 'var' for better scoping.")
                score -= 5
            if "==" in code and "===" not in code:
                suggestions.append("Use strict equality (===) instead of loose equality (==).")
                score -= 5

        # Positive feedback
        positives: List[str] = []
        if line_count > 5 and "pass" not in code:
            positives.append("The function has a reasonable implementation.")
        if any("return" in line for line in lines):
            positives.append("The function has proper return statements.")
        if any("# " in line or "//" in line for line in lines):
            positives.append("Good use of comments for documentation.")

        feedback_parts = positives + suggestions
        feedback = "\n".join(
            f"- {item}" for item in feedback_parts
        ) if feedback_parts else "Code looks reasonable. Keep practicing!"

        score = max(0, min(100, score))

        return {
            "feedback": feedback,
            "score": score,
            "suggestions": suggestions,
            "is_ai_generated": False,
        }

    def _rule_based_hint(
        self,
        challenge_context: Optional[Dict[str, Any]] = None,
        hint_level: int = 1,
    ) -> Dict[str, Any]:
        """Generate a hint from challenge data without AI.

        Args:
            challenge_context: Challenge data containing hints.
            hint_level: Which hint level to return.

        Returns:
            Hint result dictionary.
        """
        if challenge_context and "hints" in challenge_context:
            hints = challenge_context["hints"]
            if hints and hint_level <= len(hints):
                return {
                    "hint": hints[hint_level - 1],
                    "hint_level": hint_level,
                    "is_ai_generated": False,
                }

        # Generic fallback hints
        generic_hints = {
            1: "Start by understanding the problem requirements carefully. What are the inputs and outputs?",
            2: "Think about edge cases. What happens with empty input, single elements, or very large values?",
            3: "Consider the time complexity of your approach. Is there a more efficient algorithm available?",
        }

        return {
            "hint": generic_hints.get(hint_level, generic_hints[1]),
            "hint_level": hint_level,
            "is_ai_generated": False,
        }

    def _rule_based_explain(
        self,
        code: str,
        language: str,
        error: str,
    ) -> Dict[str, Any]:
        """Provide rule-based error explanation without AI.

        Matches common error patterns and provides explanations.

        Args:
            code: Source code with error.
            language: Programming language.
            error: Error message.

        Returns:
            Explanation result dictionary.
        """
        error_lower = error.lower()

        # Common error patterns
        explanations: Dict[str, str] = {
            "indexerror": (
                "IndexError: You are trying to access an index that is out of bounds. "
                "Check that your index is within the valid range of the list/string."
            ),
            "keyerror": (
                "KeyError: You are trying to access a dictionary key that does not exist. "
                "Use .get() method or check if the key exists first."
            ),
            "typeerror": (
                "TypeError: There is a type mismatch in your operation. "
                "Make sure you are using the correct types for the operation."
            ),
            "valueerror": (
                "ValueError: The function received an argument with the right type but an inappropriate value. "
                "Check the input values."
            ),
            "nameerror": (
                "NameError: A variable or function name is not defined. "
                "Check for typos and make sure the variable is defined before use."
            ),
            "syntaxerror": (
                "SyntaxError: There is a syntax error in your code. "
                "Check for missing colons, parentheses, or incorrect indentation."
            ),
            "zerodivisionerror": (
                "ZeroDivisionError: Division by zero is not allowed. "
                "Add a check to handle the case where the divisor is zero."
            ),
            "recursionerror": (
                "RecursionError: Maximum recursion depth exceeded. "
                "Your recursive function may not have a proper base case, or the input is too large for recursion."
            ),
            "timeout": (
                "Timeout: Your code took too long to execute. "
                "Consider optimizing your algorithm for better time complexity."
            ),
            "attributeerror": (
                "AttributeError: You are trying to access an attribute or method that does not exist on the object. "
                "Check the object type and available methods."
            ),
            "indentationerror": (
                "IndentationError: Python requires consistent indentation. "
                "Make sure all blocks are indented consistently (4 spaces is standard)."
            ),
            "referenceerror": (
                "ReferenceError: A variable is not defined in the current scope. "
                "Check that the variable is declared before it is used."
            ),
            "rangeerror": (
                "RangeError: A value is not in the expected range. "
                "Check array indices and loop bounds."
            ),
        }

        for pattern, explanation in explanations.items():
            if pattern in error_lower:
                return {
                    "explanation": explanation,
                    "is_ai_generated": False,
                }

        # Generic fallback
        return {
            "explanation": (
                f"Error: {error}\n\n"
                "This error occurred during code execution. "
                "Review your code logic and ensure all operations are valid for the given inputs. "
                "Check for edge cases and boundary conditions."
            ),
            "is_ai_generated": False,
        }

    # ------------------------------------------------------------------
    # Helper methods
    # ------------------------------------------------------------------

    @staticmethod
    def _build_review_prompt(
        code: str,
        language: str,
        challenge_context: Optional[Dict[str, Any]] = None,
    ) -> str:
        """Build the prompt for AI code review.

        Args:
            code: Source code.
            language: Programming language.
            challenge_context: Optional challenge data.

        Returns:
            Formatted prompt string.
        """
        prompt = f"Review this {language} code:\n\n```\n{code}\n```"
        if challenge_context:
            prompt += f"\n\nChallenge: {challenge_context.get('title', 'Unknown')}"
            prompt += f"\nDifficulty: {challenge_context.get('difficulty', 'Unknown')}"
            prompt += f"\n\nProblem: {challenge_context.get('description', '')}"
        prompt += (
            "\n\nProvide:\n"
            "1. Overall assessment\n"
            "2. Specific suggestions for improvement\n"
            "3. A score from 0-100"
        )
        return prompt

    @staticmethod
    def _estimate_score_from_feedback(feedback: str) -> Optional[int]:
        """Try to extract a score from AI feedback text.

        Args:
            feedback: The AI feedback text.

        Returns:
            Extracted score or None.
        """
        import re

        match = re.search(r"(?:score|rating)[:\s]*(\d{1,3})", feedback, re.IGNORECASE)
        if match:
            score = int(match.group(1))
            return max(0, min(100, score))
        return None

    @staticmethod
    def _extract_suggestions(feedback: str) -> List[str]:
        """Extract suggestion-like lines from feedback.

        Args:
            feedback: The feedback text.

        Returns:
            List of suggestion strings.
        """
        suggestions: List[str] = []
        lines = feedback.split("\n")
        for line in lines:
            stripped = line.strip()
            if stripped.startswith(("-", "*", "•", "1.", "2.", "3.", "4.", "5.")):
                # Remove the bullet/number prefix
                clean = re.sub(r"^[-*•\d.)\s]+", "", stripped)
                if clean and len(clean) > 10:
                    suggestions.append(clean)
        return suggestions[:10]

    @staticmethod
    def _count_nested_loops(code: str, language: str) -> int:
        """Count the maximum nesting level of loops in the code.

        Args:
            code: Source code.
            language: Programming language.

        Returns:
            Maximum nesting depth of loops.
        """
        if language == "python":
            loop_keywords = ["for ", "while "]
        elif language == "javascript":
            loop_keywords = ["for ", "while ", "for("]
        elif language == "go":
            loop_keywords = ["for "]
        elif language == "rust":
            loop_keywords = ["for ", "while ", "loop "]
        else:
            loop_keywords = ["for", "while"]

        max_depth = 0
        current_depth = 0
        indent_levels: List[int] = []

        for line in code.split("\n"):
            stripped = line.strip()
            if not stripped or stripped.startswith("#") or stripped.startswith("//"):
                continue

            is_loop = any(stripped.startswith(kw) for kw in loop_keywords)

            # Count indentation
            indent = len(line) - len(line.lstrip())

            if is_loop:
                # Check if this is a new nesting level
                if indent_levels and indent > indent_levels[-1]:
                    current_depth += 1
                    indent_levels.append(indent)
                elif not indent_levels or indent <= indent_levels[-1]:
                    # Same or outer level
                    while indent_levels and indent <= indent_levels[-1]:
                        indent_levels.pop()
                        current_depth = max(0, current_depth - 1)
                    current_depth += 1
                    indent_levels.append(indent)
                max_depth = max(max_depth, current_depth)
            else:
                # Non-loop line: check if we dedented past a loop
                while indent_levels and indent < indent_levels[-1]:
                    indent_levels.pop()
                    current_depth = max(0, current_depth - 1)

        return max_depth


# Module-level AI service instance
ai_service = AIService()
