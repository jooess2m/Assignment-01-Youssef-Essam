def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if not 2 <= len(s) <= 6:
        return False

    if not s[:2].isalpha():
        return False

    if not s.isalnum():
        return False

    digits_started = False
    for character in s:
        if character.isdigit():
            if not digits_started:
                digits_started = True
                if character == "0":
                    return False
        elif digits_started:
            return False

    return True


if __name__ == "__main__":
    main()
