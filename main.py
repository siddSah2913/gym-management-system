'''Gym Management System
Module title	Principles of Programming
Module code	    UFCFHS-30-1
Module Leader	Prashant Singh Basnet'''

from database import create_tables

def main():
    create_tables()

    print("="*25)
    print("Gym Management System")
    print("="*25)

    print("\nWelcome to the Gym Management System!")

if __name__ == "__main__":
    main()
