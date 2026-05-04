import json
import os

def get_next_test_data(state_file="data/test_data_state.json"):
    """
    Stateful data generation.
    Increments a shared counter to keep phone and email synced for easy tracking.
    No UUIDs used; just sequential numbering.
    """
    
    # Default starting values
    default_state = {
        "counter": 0,
        "phone_base": 6996000000,
        "email_prefix": "testuser_"
    }
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(state_file), exist_ok=True)
    
    if os.path.exists(state_file):
        try:
            with open(state_file, "r") as f:
                state = json.load(f)
        except (json.JSONDecodeError, ValueError):
            state = default_state
    else:
        state = default_state
        
    # Increment counter
    state["counter"] += 1
    
    # Save updated state
    with open(state_file, "w") as f:
        json.dump(state, f)
        
    # Generate synced data
    # Phone: 6995000001, 6995000002...
    # Inbox: testuser_1, testuser_2...
    phone = str(state["phone_base"] + state["counter"])
    inbox = f"{state['email_prefix']}{state['counter']}"
    email = f"{inbox}@mailinator.com"
    
    return phone, email, inbox
