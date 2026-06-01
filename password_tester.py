from zxcvbn import zxcvbn

def pass_test():
    print("Password Strength Test")
    print("0 --> Very Weak")
    print("1 --> Weak")
    print("2 --> Medium")
    print("3 --> Strong")
    print("4 --> Very Strong")
    usrname = input("Enter your username: ")
    passw = input("Enter your password: ")
    result = zxcvbn(passw, user_inputs=[usrname])
    return result['score']
print(pass_test())