import sys 
sys.stdin = open("input.txt", "r")
sys.stdout = open("output.txt", "w")
a,b = map(int, input().split())
tich = a*b
don_vi = tich%10
print(don_vi)