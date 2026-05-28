def get_valid_seed():
    """Continuously prompts the user until a valid seed is provided."""
    while True:
        user_input = input("Enter a two-digit starting seed (e.g., 11): ")
        
        # Validation 1: Must be a number
        if not user_input.isdigit():
            print("Error: Input must be a positive integer.\n")
            continue
            
        # Validation 2: Must be exactly two digits
        if len(user_input) != 2:
            print("Error: The number must be exactly two digits.\n")
            continue
            
        # Validation 3: Must not contain any zeroes
        if '0' in user_input:
            print("Error: The mathematical boundaries prohibit the use of zero.\n")
            continue
            
        return int(user_input)

def generate_nambi_sequence():
    """Generates the closed-loop sequence based on the valid seed."""
    seed = get_valid_seed()
    
    sequence = []
    current_num = seed
    
    # Generate until we hit a number we've already seen
    while current_num not in sequence:
        sequence.append(current_num)
        
        # Extract the individual digits
        tens_digit = current_num // 10
        ones_digit = current_num % 10
        
        # Calculate the sum
        digit_sum = tens_digit + ones_digit
        
        # Apply the Modulo 9 (Digital Root) logic
        if digit_sum % 9 == 0:
            next_tens = 9
        else:
            next_tens = digit_sum % 9
            
        # Concatenate: (New Modulo in Tens place) + (Previous Tens in Ones place)
        current_num = (next_tens * 10) + tens_digit

    # Display the final mathematical state
    print("\n" + "="*30)
    print(" THE NAMBI SEQUENCE")
    print("="*30)
    print(f"Initial Seed   : {seed}")
    print(f"Orbital Length : {len(sequence)} steps")
    print(f"Sequence Path  : {sequence}")
    print("="*30 + "\n")

if __name__ == "__main__":
    generate_nambi_sequence()