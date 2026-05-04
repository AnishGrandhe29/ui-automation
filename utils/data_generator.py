import json
import os

def get_next_test_data(state_file="data/test_data_state.json"):
    """Industry approach: Stateful data generation to ensure unique sequences."""
    
    # Default starting values
    default_state = {
        "last_phone": 9866297209,
        "last_email_prefix": "callmeooo_test_user",
        "last_email_index": 0
    }
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(state_file), exist_ok=True)
    
    if os.path.exists(state_file):
        with open(state_file, "r") as f:
            state = json.load(f)
    else:
        state = default_state
        
    # Increment data sequentially
    state["last_phone"] += 1
    state["last_email_index"] += 1
    
    # Save updated state
    with open(state_file, "w") as f:
        json.dump(state, f)
        
    phone = str(state["last_phone"])
    email = f"{state['last_email_prefix']}{state['last_email_index']}@mailinator.com"
    
    return phone, email
