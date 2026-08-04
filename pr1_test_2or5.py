# 1부터 100까지 2와 5의배수 확인
for i in range(1, 101):
    print(i)
    if i % 2 == 0 and i % 5 == 0:
        print("2와 5의 배수입니다")
    elif i % 2 == 0:
        print("2의 배수입니다")
    elif i % 5 == 0:
        print("5의 배수입니다")
