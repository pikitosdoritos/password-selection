import random
import sys
import time

PIN_LENGTH = 4

def generate_password():
    max_value = 10**PIN_LENGTH - 1
    password = random.randint(0, max_value)
    pwd = f"{password:0{PIN_LENGTH}d}"
    
    return pwd

REAL_PASSWORD = generate_password() 

def check_password(guess: str) -> bool:
    return guess == REAL_PASSWORD

def password_selection():
    attempts = 0
    start = time.time()
    found = False
    
    for num in range(10**PIN_LENGTH):
        guess = f"{num:0{PIN_LENGTH}d}"
        attempts += 1
        
        sys.stdout.write(f"\rTrying: {guess}")
        sys.stdout.flush()
        
        time.sleep(0.001)

        if check_password(guess):
            found = True
            break
        
    duration = time.time() - start
    
    if found:
        print(f"Password found: {guess}")
        
    else:
        print("Password not found") 
          
    print(f"Attempts: {attempts}, time: {duration}")
    
if __name__ == "__main__":
    password_selection()