"""
DecodeLabs | Project 1: Chatbot Test Suite & Demo
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

This script demonstrates the chatbot's capabilities:
  ✓ Input sanitization
  ✓ Intent matching
  ✓ Fallback handling
  ✓ Response accuracy
  ✓ Edge case handling
"""

from chatbot import LogicBasedChatbot
import sys

# Color codes for terminal output
CYAN = '\033[96m'
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BOLD = '\033[1m'
RESET = '\033[0m'

def print_header(title):
    """Print a formatted section header."""
    print(f"\n{CYAN}{BOLD}{'='*70}{RESET}")
    print(f"{CYAN}{BOLD}{title:^70}{RESET}")
    print(f"{CYAN}{BOLD}{'='*70}{RESET}\n")

def print_test(test_name, passed):
    """Print test result."""
    status = f"{GREEN}✓ PASS{RESET}" if passed else f"{RED}✗ FAIL{RESET}"
    print(f"  {status}  {test_name}")

def test_sanitization():
    """Test input sanitization."""
    print_header("TEST 1: Input Sanitization")
    bot = LogicBasedChatbot()
    
    test_cases = [
        ("HELLO", "hello", "Uppercase normalization"),
        ("  hello  ", "hello", "Whitespace trimming"),
        ("HeLLo", "hello", "Mixed case normalization"),
        ("hello\n", "hello", "Newline removal"),
        ("   HELLO   ", "hello", "Combined sanitization"),
    ]
    
    passed = 0
    for raw, expected, description in test_cases:
        result = bot.sanitize_input(raw)
        is_correct = result == expected
        print_test(f"{description}: '{raw}' → '{result}'", is_correct)
        if is_correct:
            passed += 1
    
    print(f"\n  {YELLOW}Result: {passed}/{len(test_cases)} tests passed{RESET}\n")
    return passed == len(test_cases)

def test_intent_matching():
    """Test intent recognition and response."""
    print_header("TEST 2: Intent Matching & Response")
    bot = LogicBasedChatbot()
    
    test_cases = [
        ("hello", "Hi there! 👋 Welcome! How can I help you today?", "Greeting intent"),
        ("Hi", "Hello! Nice to meet you. What's on your mind?", "Greeting variant"),
        ("what is your name", "I'm your rule-based AI assistant from DecodeLabs!", "Identity question"),
        ("help", "I can assist with greetings, questions, and general chat", "Help intent"),
        ("unknown input xyz", "I do not understand", "Fallback for unknown"),
    ]
    
    passed = 0
    for user_input, expected_substring, description in test_cases:
        response, _ = bot.process(user_input)
        # Check if expected substring is in response (allows for slight variations)
        is_correct = expected_substring in response if response else False
        print_test(f"{description}: '{user_input}' → Match found", is_correct)
        if is_correct:
            passed += 1
        else:
            print(f"    Expected substring: '{expected_substring}'")
            print(f"    Got: '{response}'")
    
    print(f"\n  {YELLOW}Result: {passed}/{len(test_cases)} tests passed{RESET}\n")
    return passed == len(test_cases)

def test_fallback_handling():
    """Test fallback mechanism for unknown inputs."""
    print_header("TEST 3: Fallback Handling")
    bot = LogicBasedChatbot()
    
    unknown_inputs = [
        "xyz123abc",
        "blahblahblah",
        "💾📱🎮",
        "---",
        "XXXXXX",
    ]
    
    fallback_response = "I do not understand"
    passed = 0
    
    for unknown_input in unknown_inputs:
        response, _ = bot.process(unknown_input)
        is_correct = fallback_response in response
        print_test(f"Fallback for '{unknown_input}'", is_correct)
        if is_correct:
            passed += 1
    
    print(f"\n  {YELLOW}Result: {passed}/{len(unknown_inputs)} tests passed{RESET}\n")
    return passed == len(unknown_inputs)

def test_conversation_history():
    """Test conversation tracking."""
    print_header("TEST 4: Conversation History & Metrics")
    bot = LogicBasedChatbot()
    
    # Simulate a conversation
    inputs = ["hello", "what is your name", "tell me a joke", "goodbye"]
    
    for user_input in inputs:
        response, _ = bot.process(user_input)
        print(f"  User: {user_input}")
        print(f"  Bot:  {response}\n")
    
    # Check history
    history_correct = len(bot.conversation_history) == len(inputs)
    counter_correct = len(bot.intent_counter) == len(inputs)
    
    print_test(f"History tracking ({len(bot.conversation_history)} entries)", history_correct)
    print_test(f"Intent counter ({len(bot.intent_counter)} unique intents)", counter_correct)
    
    if history_correct and counter_correct:
        print(f"\n  {YELLOW}Intent frequency:{RESET}")
        for intent, count in sorted(bot.intent_counter.items(), key=lambda x: -x[1]):
            print(f"    '{intent}': {count} time(s)")
    
    print()
    return history_correct and counter_correct

def test_exit_commands():
    """Test exit command variations."""
    print_header("TEST 5: Exit Command Recognition")
    bot = LogicBasedChatbot()
    
    exit_commands = [
        ("exit", "Exit command (lowercase)"),
        ("EXIT", "Exit command (uppercase)"),
        ("  exit  ", "Exit command (with spaces)"),
        ("quit", "Quit command"),
        ("bye", "Farewell command"),
        ("goodbye", "Goodbye command"),
    ]
    
    passed = 0
    for command, description in exit_commands:
        response, sanitized = bot.process(command)
        is_exit = sanitized in ['exit', 'quit', 'bye', 'goodbye', 'farewell']
        print_test(f"{description}: '{command}' recognized as exit", is_exit)
        if is_exit:
            passed += 1
    
    print(f"\n  {YELLOW}Result: {passed}/{len(exit_commands)} tests passed{RESET}\n")
    return passed == len(exit_commands)

def test_edge_cases():
    """Test edge case handling."""
    print_header("TEST 6: Edge Case Handling")
    bot = LogicBasedChatbot()
    
    edge_cases = [
        ("", "Empty input", lambda r: True),  # Should handle gracefully in main loop
        ("hello world", "Multi-word input", lambda r: "understand" in r or r is not None),
        ("helo", "Typo/misspelling", lambda r: "understand" in r),
        ("   ", "Only whitespace", lambda r: True),
        ("123456", "Numbers only", lambda r: "understand" in r),
    ]
    
    passed = 0
    for user_input, description, validator in edge_cases:
        try:
            response, _ = bot.process(user_input)
            is_valid = validator(response)
            print_test(f"{description}: '{user_input}' handled", is_valid)
            if is_valid:
                passed += 1
        except Exception as e:
            print_test(f"{description}: '{user_input}' caused error: {e}", False)
    
    print(f"\n  {YELLOW}Result: {passed}/{len(edge_cases)} tests passed{RESET}\n")
    return passed == len(edge_cases)

def test_knowledge_base_size():
    """Verify knowledge base meets specifications."""
    print_header("TEST 7: Knowledge Base Size")
    bot = LogicBasedChatbot()
    
    kb_size = len(bot.responses)
    minimum_required = 5
    
    print(f"  Knowledge base size: {kb_size} intents")
    print(f"  Minimum required: {minimum_required} intents")
    
    meets_requirement = kb_size >= minimum_required
    print_test(f"Knowledge base meets specification", meets_requirement)
    
    print(f"\n  {YELLOW}Intents in knowledge base:{RESET}")
    for i, intent in enumerate(bot.responses.keys(), 1):
        response_preview = bot.responses[intent][:50] if bot.responses[intent] else "(exit command)"
        print(f"    {i}. '{intent}' → '{response_preview}...'")
    
    print()
    return meets_requirement

def run_full_demo():
    """Run an interactive demo."""
    print_header("INTERACTIVE DEMO: Full Chatbot Session")
    print(f"{YELLOW}This demo shows the chatbot in action.{RESET}")
    print(f"{YELLOW}A real user would type their own inputs.{RESET}\n")
    
    bot = LogicBasedChatbot()
    
    # Simulated conversation
    demo_inputs = [
        "Hello",
        "What is your name?",
        "How does this work?",
        "Tell me a joke",
        "Thank you!",
        "help",
        "goodbye"
    ]
    
    for user_input in demo_inputs:
        print(f"{BOLD}You:{RESET} {user_input}")
        response, sanitized = bot.process(user_input)
        
        if sanitized in ['exit', 'quit', 'bye', 'goodbye', 'farewell']:
            print(f"{BOLD}Bot:{RESET} {response}\n")
            print(f"{YELLOW}[Session ended]{RESET}\n")
            break
        
        print(f"{BOLD}Bot:{RESET} {response}\n")

def main():
    """Run all tests and report results."""
    print(f"\n{CYAN}{BOLD}")
    print("╔" + "═"*68 + "╗")
    print("║" + " "*68 + "║")
    print("║" + "DecodeLabs | Project 1: Rule-Based AI Chatbot".center(68) + "║")
    print("║" + "Test Suite & Validation".center(68) + "║")
    print("║" + " "*68 + "║")
    print("╚" + "═"*68 + "╝")
    print(f"{RESET}")
    
    # Run all tests
    tests = [
        ("Sanitization", test_sanitization),
        ("Intent Matching", test_intent_matching),
        ("Fallback Handling", test_fallback_handling),
        ("Conversation History", test_conversation_history),
        ("Exit Commands", test_exit_commands),
        ("Edge Cases", test_edge_cases),
        ("Knowledge Base", test_knowledge_base_size),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            passed = test_func()
            results.append((test_name, passed))
        except Exception as e:
            print(f"{RED}ERROR in {test_name}: {e}{RESET}\n")
            results.append((test_name, False))
    
    # Run interactive demo
    run_full_demo()
    
    # Final report
    print_header("FINAL TEST REPORT")
    
    passed_count = sum(1 for _, passed in results if passed)
    total_count = len(results)
    
    for test_name, passed in results:
        status = f"{GREEN}✓ PASSED{RESET}" if passed else f"{RED}✗ FAILED{RESET}"
        print(f"  {status}  {test_name}")
    
    print()
    pass_percentage = (passed_count / total_count * 100) if total_count > 0 else 0
    
    if passed_count == total_count:
        print(f"{GREEN}{BOLD}✓ ALL TESTS PASSED ({pass_percentage:.0f}%){RESET}")
        print(f"{GREEN}Project 1 Specification: COMPLETE ✓{RESET}\n")
    else:
        print(f"{YELLOW}{BOLD}⚠ {passed_count}/{total_count} tests passed ({pass_percentage:.0f}%){RESET}\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{YELLOW}Test suite interrupted by user.{RESET}\n")
        sys.exit(0)
