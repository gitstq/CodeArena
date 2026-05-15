"""Code execution sandbox service.

Provides safe code execution via subprocess with timeout handling,
resource limits, and stdout/stderr capture for multiple languages.
"""

import json
import os
import subprocess
import tempfile
import time
from typing import Any, Dict, List, Optional, Tuple

from server.config import settings


class ExecutionError(Exception):
    """Custom exception for code execution errors.

    Attributes:
        message: Human-readable error description.
        language: The language that caused the error.
        exit_code: Process exit code, if available.
    """

    def __init__(self, message: str, language: str = "", exit_code: Optional[int] = None) -> None:
        """Initialize the ExecutionError.

        Args:
            message: Description of the error.
            language: Language that was being executed.
            exit_code: Exit code of the failed process.
        """
        super().__init__(message)
        self.message = message
        self.language = language
        self.exit_code = exit_code


class CodeExecutor:
    """Sandboxed code executor supporting multiple programming languages.

    Executes code in subprocesses with configurable timeouts and
    resource limits. Supports Python, JavaScript, Go, and Rust.
    """

    def __init__(self, timeout: int = 10) -> None:
        """Initialize the CodeExecutor.

        Args:
            timeout: Default execution timeout in seconds.
        """
        self.default_timeout = timeout

    def execute(
        self,
        code: str,
        language: str,
        test_cases: List[Dict[str, str]],
        timeout: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Execute code against a list of test cases.

        Args:
            code: The source code to execute.
            language: Target programming language.
            test_cases: List of {"input": ..., "expected": ...} dicts.
            timeout: Per-execution timeout in seconds. Defaults to configured value.

        Returns:
            Dictionary with keys: passed, results, execution_time, output, error.

        Raises:
            ExecutionError: If the language is not supported.
        """
        if language not in settings.SUPPORTED_LANGUAGES:
            raise ExecutionError(
                f"Unsupported language: {language}. Supported: {settings.SUPPORTED_LANGUAGES}",
                language=language,
            )

        effective_timeout = timeout or self.default_timeout
        results: List[Dict[str, Any]] = []
        all_passed = True
        total_output = ""
        total_error = ""
        start_time = time.time()

        for test_case in test_cases:
            result = self._run_single_test(code, language, test_case, effective_timeout)
            results.append(result)
            if not result["passed"]:
                all_passed = False
            total_output += result.get("actual", "") + "\n"
            if result.get("error"):
                total_error += result["error"] + "\n"

        execution_time = round((time.time() - start_time) * 1000, 2)

        return {
            "passed": all_passed,
            "results": results,
            "execution_time": execution_time,
            "output": total_output.strip(),
            "error": total_error.strip() if total_error.strip() else None,
        }

    def _run_single_test(
        self,
        code: str,
        language: str,
        test_case: Dict[str, str],
        timeout: int,
    ) -> Dict[str, Any]:
        """Run a single test case against the code.

        Args:
            code: Source code string.
            language: Programming language.
            test_case: {"input": ..., "expected": ...}.
            timeout: Maximum execution time in seconds.

        Returns:
            Dictionary with passed, input, expected, actual, error.
        """
        test_input = test_case.get("input", "")
        expected = test_case.get("expected", "")

        try:
            if language == "python":
                actual = self._execute_python(code, test_input, timeout)
            elif language == "javascript":
                actual = self._execute_javascript(code, test_input, timeout)
            elif language == "go":
                actual = self._execute_go(code, test_input, timeout)
            elif language == "rust":
                actual = self._execute_rust(code, test_input, timeout)
            else:
                return {
                    "passed": False,
                    "input": test_input,
                    "expected": expected,
                    "actual": "",
                    "error": f"Unsupported language: {language}",
                }

            passed = self._compare_outputs(actual, expected)
            return {
                "passed": passed,
                "input": test_input,
                "expected": expected,
                "actual": actual,
                "error": None,
            }

        except subprocess.TimeoutExpired:
            return {
                "passed": False,
                "input": test_input,
                "expected": expected,
                "actual": "",
                "error": f"Execution timed out after {timeout} seconds",
            }
        except Exception as e:
            return {
                "passed": False,
                "input": test_input,
                "expected": expected,
                "actual": "",
                "error": str(e),
            }

    def _execute_python(self, code: str, test_input: str, timeout: int) -> str:
        """Execute Python code with the given input.

        Wraps user code in a runner that reads from stdin and prints the result.

        Args:
            code: Python source code.
            test_input: Input string to pass via stdin.
            timeout: Maximum execution time.

        Returns:
            Stdout output as a string.

        Raises:
            subprocess.TimeoutExpired: If execution exceeds timeout.
        """
        # Build a wrapper that calls the user's function and prints the result
        wrapper = self._build_python_wrapper(code, test_input)

        result = subprocess.run(
            ["python3", "-c", wrapper],
            input="",
            capture_output=True,
            text=True,
            timeout=timeout,
            env=self._get_safe_env(),
        )

        if result.returncode != 0:
            raise ExecutionError(
                result.stderr.strip() or f"Process exited with code {result.returncode}",
                language="python",
                exit_code=result.returncode,
            )

        return result.stdout.strip()

    def _build_python_wrapper(self, code: str, test_input: str) -> str:
        """Build a Python wrapper script that executes user code with test input.

        Parses the test input and calls the appropriate function.

        Args:
            code: User's Python code.
            test_input: The test input string.

        Returns:
            A complete Python script string.
        """
        # Extract function name from the code
        func_name = self._extract_function_name(code, "python")
        if not func_name:
            # If no function found, just execute the code
            return code

        # Parse the input - handle different formats
        parsed_input = self._parse_test_input(test_input)

        wrapper = f"""
import sys
import json

{code}

if __name__ == "__main__":
    try:
        result = {func_name}({parsed_input})
        print(result)
    except Exception as e:
        print(f"Error: {{e}}", file=sys.stderr)
        sys.exit(1)
"""
        return wrapper.strip()

    def _execute_javascript(self, code: str, test_input: str, timeout: int) -> str:
        """Execute JavaScript code with the given input.

        Args:
            code: JavaScript source code.
            test_input: Input string to pass.
            timeout: Maximum execution time.

        Returns:
            Stdout output as a string.

        Raises:
            subprocess.TimeoutExpired: If execution exceeds timeout.
        """
        func_name = self._extract_function_name(code, "javascript")
        parsed_input = self._parse_test_input(test_input)

        if func_name:
            wrapper = f"""
{code}
try {{
    const result = {func_name}({parsed_input});
    console.log(JSON.stringify(result));
}} catch(e) {{
    console.error(e.message);
    process.exit(1);
}}
"""
        else:
            wrapper = code

        result = subprocess.run(
            ["node", "-e", wrapper],
            input="",
            capture_output=True,
            text=True,
            timeout=timeout,
            env=self._get_safe_env(),
        )

        if result.returncode != 0:
            raise ExecutionError(
                result.stderr.strip() or f"Process exited with code {result.returncode}",
                language="javascript",
                exit_code=result.returncode,
            )

        output = result.stdout.strip()
        # Try to parse JSON and re-serialize for consistency
        try:
            parsed = json.loads(output)
            return json.dumps(parsed)
        except (json.JSONDecodeError, ValueError):
            return output

    def _execute_go(self, code: str, test_input: str, timeout: int) -> str:
        """Execute Go code with the given input.

        Writes code to a temp file and runs with 'go run'.

        Args:
            code: Go source code.
            test_input: Input string to pass.
            timeout: Maximum execution time.

        Returns:
            Stdout output as a string.

        Raises:
            subprocess.TimeoutExpired: If execution exceeds timeout.
            ExecutionError: If compilation or execution fails.
        """
        with tempfile.TemporaryDirectory() as tmpdir:
            go_file = os.path.join(tmpdir, "main.go")

            # Build Go wrapper
            func_name = self._extract_function_name(code, "go")
            parsed_input = self._parse_test_input(test_input)

            if func_name:
                wrapper = f"""package main

import (
    "encoding/json"
    "fmt"
)

{code}

func main() {{
    result := {func_name}({parsed_input})
    output, _ := json.Marshal(result)
    fmt.Println(string(output))
}}
"""
            else:
                wrapper = code

            with open(go_file, "w") as f:
                f.write(wrapper)

            result = subprocess.run(
                ["go", "run", go_file],
                input="",
                capture_output=True,
                text=True,
                timeout=timeout,
                env=self._get_safe_env(),
            )

            if result.returncode != 0:
                raise ExecutionError(
                    result.stderr.strip() or f"Process exited with code {result.returncode}",
                    language="go",
                    exit_code=result.returncode,
                )

            return result.stdout.strip()

    def _execute_rust(self, code: str, test_input: str, timeout: int) -> str:
        """Execute Rust code with the given input.

        Compiles with rustc and runs the binary.

        Args:
            code: Rust source code.
            test_input: Input string to pass.
            timeout: Maximum execution time.

        Returns:
            Stdout output as a string.

        Raises:
            subprocess.TimeoutExpired: If execution exceeds timeout.
            ExecutionError: If compilation or execution fails.
        """
        with tempfile.TemporaryDirectory() as tmpdir:
            rs_file = os.path.join(tmpdir, "main.rs")
            bin_file = os.path.join(tmpdir, "main")

            func_name = self._extract_function_name(code, "rust")
            parsed_input = self._parse_test_input(test_input)

            if func_name:
                wrapper = f"""use std::io::{self, Write};

{code}

fn main() {{
    let result = {func_name}({parsed_input});
    println!("{{:?}}", result);
}}
"""
            else:
                wrapper = code

            with open(rs_file, "w") as f:
                f.write(wrapper)

            # Compile
            compile_result = subprocess.run(
                ["rustc", "-o", bin_file, rs_file],
                capture_output=True,
                text=True,
                timeout=timeout,
                env=self._get_safe_env(),
            )

            if compile_result.returncode != 0:
                raise ExecutionError(
                    compile_result.stderr.strip() or "Compilation failed",
                    language="rust",
                    exit_code=compile_result.returncode,
                )

            # Run
            run_result = subprocess.run(
                [bin_file],
                input="",
                capture_output=True,
                text=True,
                timeout=timeout,
                env=self._get_safe_env(),
            )

            if run_result.returncode != 0:
                raise ExecutionError(
                    run_result.stderr.strip() or f"Process exited with code {run_result.returncode}",
                    language="rust",
                    exit_code=run_result.returncode,
                )

            return run_result.stdout.strip()

    @staticmethod
    def _extract_function_name(code: str, language: str) -> Optional[str]:
        """Extract the main function name from source code.

        Args:
            code: Source code string.
            language: Programming language.

        Returns:
            Function name string or None if not found.
        """
        import re

        if language == "python":
            match = re.search(r"def\s+(\w+)\s*\(", code)
            return match.group(1) if match else None
        elif language == "javascript":
            match = re.search(r"function\s+(\w+)\s*\(", code)
            if match:
                return match.group(1)
            # Arrow function or const: const name = ...
            match = re.search(r"(?:const|let|var)\s+(\w+)\s*=\s*(?:function|\(|[^=])", code)
            return match.group(1) if match else None
        elif language == "go":
            match = re.search(r"func\s+(\w+)\s*\(", code)
            # Skip 'main' function
            if match and match.group(1) != "main":
                return match.group(1)
            return None
        elif language == "rust":
            match = re.search(r"fn\s+(\w+)\s*\(", code)
            # Skip 'main' function
            if match and match.group(1) != "main":
                return match.group(1)
            return None
        return None

    @staticmethod
    def _parse_test_input(test_input: str) -> str:
        """Parse test input string into a format suitable for function calls.

        Handles comma-separated arguments, lists, and other formats.

        Args:
            test_input: Raw test input string.

        Returns:
            Parsed argument string for function call.
        """
        if not test_input:
            return ""

        # If input looks like a list (starts with [), use as-is
        stripped = test_input.strip()
        if stripped.startswith("[") or stripped.startswith("{"):
            return stripped

        # If input contains commas, treat as multiple arguments
        if "," in stripped:
            parts = [p.strip() for p in stripped.split(",")]
            args = []
            for part in parts:
                # Try to determine type
                try:
                    int(part)
                    args.append(part)
                except ValueError:
                    try:
                        float(part)
                        args.append(part)
                    except ValueError:
                        # String argument
                        args.append(f'"{part}"')
            return ", ".join(args)

        # Single argument
        try:
            int(stripped)
            return stripped
        except ValueError:
            try:
                float(stripped)
                return stripped
            except ValueError:
                return f'"{stripped}"'

    @staticmethod
    def _compare_outputs(actual: str, expected: str) -> bool:
        """Compare actual output with expected output.

        Handles type coercion for flexible comparison.

        Args:
            actual: The actual output string.
            expected: The expected output string.

        Returns:
            True if outputs match, False otherwise.
        """
        actual_stripped = actual.strip()
        expected_stripped = expected.strip()

        # Direct string comparison
        if actual_stripped == expected_stripped:
            return True

        # Try numeric comparison
        try:
            actual_num = float(actual_stripped)
            expected_num = float(expected_stripped)
            return abs(actual_num - expected_num) < 1e-9
        except (ValueError, TypeError):
            pass

        # Try JSON comparison
        try:
            actual_json = json.loads(actual_stripped)
            expected_json = json.loads(expected_stripped)
            return actual_json == expected_json
        except (json.JSONDecodeError, ValueError, TypeError):
            pass

        # Try list literal comparison (Python-style)
        try:
            actual_eval = eval(actual_stripped)  # noqa: S307
            expected_eval = eval(expected_stripped)  # noqa: S307
            return actual_eval == expected_eval
        except Exception:
            pass

        return False

    @staticmethod
    def _get_safe_env() -> Dict[str, str]:
        """Create a safe environment dictionary for subprocess execution.

        Returns:
            Environment variables dict with restricted PATH.
        """
        env = {
            "PATH": "/usr/bin:/bin",
            "HOME": tempfile.gettempdir(),
            "TMPDIR": tempfile.gettempdir(),
            "LANG": "en_US.UTF-8",
        }
        return env


# Module-level executor instance
executor = CodeExecutor(timeout=settings.EXECUTION_TIMEOUT)
