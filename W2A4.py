import sys 
sys.stdin = open("input.txt", "r")
sys.stdout = open("output.txt", "w")
a1,b1,c1,a2,b2,a3 = map(int , input().split())
TB = ((a1+b1+c1)+2*(a2+b2)+3*a3)/10
print('diem trung binh la: ', TB)