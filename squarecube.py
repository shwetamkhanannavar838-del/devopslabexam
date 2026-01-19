def square_cube(num):
    return num*num, num*num*num

if __name__ == "__main__":
    import sys
    print("=== Square & Cube ===")

    try:
        if len(sys.argv) == 2:
            num = int(sys.argv[1])
        else:
            num = int(input("Enter number: "))

        sq, cu = square_cube(num)
        print("number:",num)
        print("Square:", sq)
        print("Cube:", cu)

    except ValueError:
        print("Invalid input")