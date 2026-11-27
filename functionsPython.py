def add(num1, num2):
    return num1+num2

def main():
    a = int(input('Enter one number:'))
    b = int(input('Enter another number:'))
    result = add(a,b)
    print('The result of the addition is',result)

    while(result):
        print('$')
        result-=1

main()

    