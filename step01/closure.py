def outer(x):
    def inner(y):
        return x + y  # 외부 함수의 변수 x를 참조
    return inner

def add_seven(y):
    return 7 + y

add_ten = outer(10)
print(add_ten(5))  # 15 (outer가 끝났어도 x=10을 기억)
print(add_ten.__closure__[0].cell_contents)  # 10

add_five = outer(5)
print(add_five(5))

add_three = outer(3)

result = add_seven(5)

print(add_ten(result))