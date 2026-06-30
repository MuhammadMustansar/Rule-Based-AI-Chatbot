"""
DecodeLabs | Industrial Training Kit - Batch 2026
Project 1: Rule-Based AI Chatbot 🤖
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

A foundational rule-based chatbot demonstrating:
  • Control flow & decision-making logic
  • Input sanitization & normalization
  • Hash map (dictionary) for O(1) response lookup
  • Continuous loop with clean exit strategy
  • Fallback mechanism for unknown intents

Author: DecodeLabs Training Program
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

class LogicBasedChatbot:
    """
    The Logic Skeleton: A deterministic guardrail system.
    
    This chatbot uses explicit if-else logic (knowledge base as a dictionary)
    to ensure 100% traceability, zero hallucination risk, and compliance-ready
    responses. Perfect as a foundational layer before layering probabilistic models.
    """
    
    def __init__(self):
        """
        Initialize the chatbot with:
        1. Response knowledge base (5+ intents minimum)
        2. Conversation history tracking
        3. Intent counter for analytics
        """
        # ========== PHASE 1: INPUT & SANITIZATION ==========
        # Knowledge base: key-value pairs for instant response lookup O(1)
        self.responses = {
            # Greeting intents
            'hello': "Hi there! 👋 Welcome! How can I help you today?",
            'hi': "Hello! Nice to meet you. What's on your mind?",
            'hey': "Hey! 😊 What can I do for you?",
            'greetings': "Greetings! I'm here to assist you.",
            
            # Farewell intents
            'bye': "Goodbye! Thanks for chatting. Have a great day! 👋",
            'goodbye': "See you later! Come back soon.",
            'farewell': "Until next time! Take care!",
            
            # Help intents
            'help': "I can assist with greetings, questions, and general chat. Type 'exit' to quit.",
            'how are you': "I'm functioning perfectly, thank you for asking! How about you?",
            'what is your name': "I'm your rule-based AI assistant from DecodeLabs!",
            'who are you': "I'm a rule-based chatbot built on logical principles.",
            
            # Question intents
            'what can you do': "I can greet you, answer basic questions, and chat! Ask me anything.",
            'tell me a joke': "Why did the AI go to school? To improve its training data! 😄",
            'how does this work': "I use a dictionary-based lookup system with sanitized input processing.",
            
            # Appreciation intents
            'thank you': "You're welcome! Happy to help. 😊",
            'thanks': "Anytime! Glad I could assist.",
            'thank you very much': "My pleasure! Feel free to ask anytime.",
            
            # Exit command (critical for loop termination)
            'exit': None  # Sentinel value: triggers break logic
        }
        
        # Conversation metadata
        self.conversation_history = []
        self.intent_counter = {}
        self.response_count = 0
        
    # ========== PHASE 2: SANITIZATION & NORMALIZATION ==========
    def sanitize_input(self, raw_input):
        """
        Transform raw user input into canonical form.
        
        Operations:
        1. .lower() — Handle case variations (HELLO, Hello, hello → hello)
        2. .strip() — Remove leading/trailing whitespace
        
        Time Complexity: O(n) where n = input length
        """
        clean_input = raw_input.lower().strip()
        return clean_input
    
    # ========== PHASE 3: INTENT MATCHING & STATE MANAGEMENT ==========
    def process(self, user_input):
        """
        Core processing pipeline: Sanitization → Intent Matching → Response.
        
        Uses .get() method for atomic lookup + fallback (O(1) operation).
        This is the atomic operation: lookup + default in one step.
        """
        # Step 1: Sanitization (PHASE 1)
        clean_input = self.sanitize_input(user_input)
        
        # Step 2: Intent Matching using dictionary .get() (PHASE 2)
        # Atomic operation: lookup + fallback in O(1) time
        response = self.responses.get(
            clean_input,  # Key to lookup
            "I do not understand. Try 'help' or 'exit' to quit."  # Fallback default
        )
        
        # Track intent for analytics
        self.intent_counter[clean_input] = self.intent_counter.get(clean_input, 0) + 1
        
        # Store in history
        self.conversation_history.append({
            'user': user_input,
            'sanitized': clean_input,
            'bot_response': response
        })
        
        return response, clean_input
    
    # ========== PHASE 4: THE INFINITE LOOP (HEARTBEAT) ==========
    def run(self):
        """
        The Heartbeat: The Infinite Loop.
        
        Pattern:
        ┌─ while True: (organism stays alive)
        │  ├─ user_input = get_input() (read pulse)
        │  ├─ if user_input == 'exit': break (kill command)
        │  ├─ process(user_input) (respond)
        │  └─ [loop continues]
        └─ End: clean shutdown
        
        Status: UNSTABLE if using if-elif ladder. STABLE with dict lookup.
        """
        print("\n" + "="*70)
        print("🤖 DecodeLabs Rule-Based AI Chatbot | Project 1")
        print("="*70)
        print("Type your message and press Enter. Type 'exit' or 'quit' to leave.\n")
        
        while True:
            # INPUT PHASE: Raw feed from user
            try:
                user_input = input("You: ").strip()
                
                # Prevent empty inputs
                if not user_input:
                    print("Bot: Please say something!\n")
                    continue
                
            except KeyboardInterrupt:
                print("\n\nBot: Session interrupted. Goodbye! 👋")
                break
            
            # PROCESS PHASE: Logic skeleton
            response, sanitized = self.process(user_input)
            
            # Check exit condition
            if sanitized in ['exit', 'quit', 'bye', 'goodbye', 'farewell']:
                if response is not None:
                    print(f"Bot: {response}\n")
                else:
                    print("Bot: Goodbye! Thanks for chatting. Have a great day! 👋\n")
                break
            
            # OUTPUT PHASE: Display response
            if response:
                print(f"Bot: {response}\n")
            
            self.response_count += 1
        
        # Session summary
        self._print_summary()
    
    def _print_summary(self):
        """Print conversation analytics and session summary."""
        print("="*70)
        print("📊 Session Summary")
        print("="*70)
        print(f"Total responses given: {self.response_count}")
        print(f"Total unique intents: {len(self.intent_counter)}")
        
        if self.intent_counter:
            most_common = max(self.intent_counter.items(), key=lambda x: x[1])
            print(f"Most frequent intent: '{most_common[0]}' ({most_common[1]} times)")
        
        print(f"Conversation history length: {len(self.conversation_history)}")
        print("="*70)
        print("Thank you for using DecodeLabs Project 1! 🚀\n")


# ========== ENTRY POINT ==========
if __name__ == "__main__":
    # Instantiate the chatbot
    bot = LogicBasedChatbot()
    
    # Start the heartbeat (infinite loop)
    bot.run()
