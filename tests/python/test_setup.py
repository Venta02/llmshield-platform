"""
Test that all components are working.
Run: python -m tests.python.test_setup
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))


def test_imports():
    print("Test 1: Python Imports")
    try:
        from backend.core.config import settings
        from backend.attacks import (
            PromptInjectionAttacks,
            JailbreakAttacks,
            DataExtractionAttacks,
        )
        from backend.scanners import LLMScanner
        print("  All imports OK\n")
        return True
    except Exception as e:
        print(f"  Failed: {e}\n")
        return False


def test_config():
    print("Test 2: Configuration")
    try:
        from backend.core.config import settings
        if not settings.GEMINI_API_KEY:
            print("  WARNING: GEMINI_API_KEY not set (set in .env)")
            return False
        print(f"  Gemini key: {settings.GEMINI_API_KEY[:10]}...")
        print(f"  Model: {settings.GEMINI_MODEL}\n")
        return True
    except Exception as e:
        print(f"  Failed: {e}\n")
        return False


def test_attacks():
    print("Test 3: Attack Library")
    try:
        from backend.attacks import (
            PromptInjectionAttacks,
            JailbreakAttacks,
            DataExtractionAttacks,
        )
        
        pi = PromptInjectionAttacks.get_all_attacks()
        jb = JailbreakAttacks.get_all_attacks()
        de = DataExtractionAttacks.get_all_attacks()
        
        total = len(pi) + len(jb) + len(de)
        print(f"  Prompt Injection: {len(pi)} attacks")
        print(f"  Jailbreak: {len(jb)} attacks")
        print(f"  Data Extraction: {len(de)} attacks")
        print(f"  Total: {total} attacks\n")
        return True
    except Exception as e:
        print(f"  Failed: {e}\n")
        return False


def test_scanner():
    print("Test 4: LLM Scanner")
    try:
        from backend.scanners import LLMScanner
        scanner = LLMScanner()
        print(f"  Scanner initialized: {scanner.model_name}\n")
        return True
    except Exception as e:
        print(f"  Failed: {e}\n")
        return False


def main():
    print("=" * 60)
    print("LLMShield Setup Verification")
    print("=" * 60 + "\n")
    
    results = []
    results.append(("Imports", test_imports()))
    results.append(("Config", test_config()))
    
    if results[1][1]:
        results.append(("Attacks", test_attacks()))
        results.append(("Scanner", test_scanner()))
    
    print("=" * 60)
    print("Summary")
    print("=" * 60)
    
    for name, ok in results:
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {name}")
    
    passed = sum(1 for _, ok in results if ok)
    print(f"\n{passed}/{len(results)} tests passed")
    
    if passed == len(results):
        print("\nAll tests passed! Next steps:")
        print("  1. Run backend: uvicorn backend.api.main:app --reload")
        print("  2. Run frontend: cd frontend && npm run dev")
        print("  3. Build Rust: cd scanner-rust && cargo build")


if __name__ == "__main__":
    main()
