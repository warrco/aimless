from functions.run_python_file import run_python_file

def test():
    result = run_python_file("calculator", "tests.py")
    print("Results:")
    print(result)
    print("")

if __name__ == '__main__':
    test()