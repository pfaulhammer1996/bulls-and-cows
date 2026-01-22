import random

def generate_secret_number():
    """Vygeneruje tajné číslo jako string."""
    # Ukázka práce s Listem
    digits = list(range(10))
    random.shuffle(digits)
    
    # První nesmí být nula, tak ji prohodíme, pokud tam je
    if digits[0] == 0:
        digits[0] = digits[1]
        digits[1] = 0
    
    # Vezmeme první 4 čísla
    secret_list = digits[:4]
    
    # Převedeme na string
    secret_string = ""
    for d in secret_list:
        secret_string += str(d)
        
    return secret_string

def get_bulls_and_cows(secret, guess):
    """Vrátí počet bulls a cows jako Tuple."""
    bulls = 0
    cows = 0

    # Počítáme bulls
    for i in range(4):
        if guess[i] == secret[i]:
            bulls += 1
            
    # Počítáme cows
    for i in range(4):
        if guess[i] in secret and guess[i] != secret[i]:
            cows += 1
            
    # Ukázka práce s Tuplem (návrat dvou hodnot)
    return (bulls, cows)

def check_input(user_input):
    """Zkontroluje vstup a vrátí chybovou hlášku nebo None, pokud je OK."""
    if len(user_input) != 4:
        return "You must enter exactly 4 digits!"
        
    if not user_input.isdigit():
        return "You must enter only digits (0-9)!"
        
    if user_input[0] == '0':
        return "The number cannot start with zero!"
        
    # Kontrola duplicit pomocí setu (množiny) - často se učí v kurzech
    if len(set(user_input)) != 4:
        return "All digits must be unique!"
        
    return None

def main():
    print("Hi there!")
    print("-" * 47)
    print("I've generated a random 4 digit number for you.")
    print("Let's play a bulls and cows game.")
    print("-" * 47)

    secret_number = generate_secret_number()
    # print(secret_number) # Pro testování
    
    attempts = 0
    
    while True:
        guess = input("Enter a number: ")
        
        # Validace
        error = check_input(guess)
        if error:
            print(error)
            continue
            
        attempts += 1
        
        # Rozbalení Tuplu do proměnných
        bulls, cows = get_bulls_and_cows(secret_number, guess)
        
        # Kontrola výhry
        if bulls == 4:
            print("Correct, you've guessed the right number")
            print(f"in {attempts} guesses!")
            
            if attempts <= 3:
                print("That's amazing!")
            elif attempts <= 6:
                print("That's great!")
            elif attempts <= 10:
                print("That's good!")
            else:
                print("You can do better next time!")
            break
            
        # Formátování výstupu (jednotné vs množné číslo)
        bull_text = "bull"
        if bulls != 1:
            bull_text = "bulls"
            
        cow_text = "cow"
        if cows != 1:
            cow_text = "cows"
            
        print(f"{bulls} {bull_text}, {cows} {cow_text}")
        print("-" * 47)

# Spuštění programu
if __name__ == "__main__":
    main()
