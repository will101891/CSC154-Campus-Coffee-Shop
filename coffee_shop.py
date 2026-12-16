"""CSC-154 Campus Coffee Shop Ordering System - Stage 1."""


def main():
    print('Welcome to the Campus Coffee Shop!')
    while True:
        print('\n1. Customer\n2. Barista\n3. Manager\n4. Exit')
        choice = input('Select an option: ').strip()
        if choice == '1':
            print('Customer menu - coming in Stage 3.')
        elif choice == '2':
            print('Barista menu - coming in Stage 4.')
        elif choice == '3':
            print('Manager menu - coming in Stage 5.')
        elif choice == '4':
            print('Thank you for visiting!')
            break
        else:
            print('Invalid option. Please enter 1, 2, 3, or 4.')


if __name__ == '__main__':
    main()
