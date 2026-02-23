"""This tool lets you select a number of random items from an array. It is useful for assigning each item a specific type or value. Made by VYSTEPO."""

# --- LIBRARIES ---
import random

# --- VARIABLES ---
examplearray: list = ["John", 92.0, True, 23, "Hello world!", None]

# --- FUNCTION ---
def select(array: list, count: int, allowduplicates: bool) -> list:
    # --- USEFUL INFORMATION ---
    """Selects a number of random items from the array.\n
    The variable \"array\" asks for a list containing the items wanted to be picked.\n
    The variable \"count\" asks for the number (integer) of selections.\n
    The variable \"allowduplicates\" is a boolean which allows the picks to repeat themselves.\n
    """

    # --- VARIABLES ---
    pickeditems: list = []
    lastpicked: int

    # --- OVERFLOW PREVENTER ---
    if not allowduplicates and count > len(array):
        raise ValueError("Cannot pick more unique items than exist in array.")
    
    # --- CHOOSES THE RANDOM ITEMS ---
    while len(pickeditems) < count:
        # --- ASSIGN A RANDOM NUMBER BETWEEN THE FIRST ITEM AND THE LAST ITEM ---
        lastpicked = random.randint(0, len(array) - 1)

        # --- IF DUPLICATES ARE ALLOWED ---
        if allowduplicates:
            pickeditems.append(array[lastpicked])
            
        # --- IF DUPLICATES ARE NOT ALLOWED ---
        else:
            if array[lastpicked] not in pickeditems:
                pickeditems.append(array[lastpicked])

    
    # --- RETURN THE LIST ---
    return pickeditems

# --- EXAMPLE USAGE ---
if __name__ == "__main__":
    print(select(examplearray, 3, False))