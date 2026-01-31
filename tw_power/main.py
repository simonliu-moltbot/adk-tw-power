import sys
import asyncio
from dotenv import load_dotenv
from .agent import agent

load_dotenv()

async def main():
    print("🔋 Taiwan Power Monitor CLI (Type 'quit' to exit)")
    
    # Initialize session
    chat = agent.client.chats.create(model=agent.model)
    
    while True:
        try:
            user_input = input("\nUser: ")
            if user_input.lower() in ["quit", "exit"]:
                break
                
            response = chat.send_message(
                user_input,
                tools=agent.tools
            )
            
            # Print text parts
            for part in response.candidates[0].content.parts:
                if part.text:
                    print(f"Agent: {part.text}")
                    
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())
