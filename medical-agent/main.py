#!/usr/bin/env python3
"""
Main entry point for the Medical Agent.

This script provides an interactive command-line interface to interact
with the medical agent.
"""

from medical_agent import create_medical_agent


def main():
    """Run the medical agent in interactive mode."""
    print("=" * 60)
    print("Medical Agent - Healthcare Information Assistant")
    print("=" * 60)
    print("\nThis agent provides educational information about medical")
    print("terminology and healthcare topics.")
    print("\nType 'quit' or 'exit' to end the session.")
    print("Type 'help' for usage information.")
    print("-" * 60)

    agent = create_medical_agent()

    while True:
        try:
            user_input = input("\nYou: ").strip()

            if not user_input:
                continue

            if user_input.lower() in ("quit", "exit"):
                print("\nThank you for using the Medical Agent. Goodbye!")
                break

            if user_input.lower() == "help":
                print("\n--- Help ---")
                print("Ask any medical or healthcare-related question.")
                print("Examples:")
                print("  - What is hypertension?")
                print("  - Explain the difference between MRI and CT scan")
                print("  - What does CBC stand for in blood tests?")
                print("  - Describe the symptoms of diabetes")
                print("-" * 40)
                continue

            print("\nAgent: ", end="")
            response = agent(user_input)
            print(response)

        except KeyboardInterrupt:
            print("\n\nSession interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\nError: {e}")
            print("Please try again or type 'quit' to exit.")


if __name__ == "__main__":
    main()
