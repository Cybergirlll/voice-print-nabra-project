from capture_voice import capture_voice
from process_voice import process_voice
from authenticate import authenticate

def main():
    print("Welcome to Voiceprint Authentication")
    
    # Capture voice input from the user
    voice_data = capture_voice()
    
    # Process the captured voice data
    processed_data = process_voice(voice_data)
    
    # Authenticate the user
    result = authenticate(processed_data)
    
    if result:
        print("Authentication successful!")
    else:
        print("Authentication failed!")

if __name__ == "__main__":
    main()