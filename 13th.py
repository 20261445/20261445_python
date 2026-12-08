
inFp = None
inStr = ""

inFp = open("C:/Temp/data1.txt", "r", encoding="utf-8")

for line in inFp:
    print(line, end="")

inFp.close()

#ㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡㅡ

outFp = None
outStr = ""

outFp = open("C:/Temp/data2.txt", "w", encoding="utf-8")

while True:
    outStr = input("내용 입력: ")
    if outStr:
        outFp.write(outStr + "\n")
    else:
        break

outFp.close()
print("--- 정상적으로 파일에 씀 ---")

