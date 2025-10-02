import sys 
sys.stdin = open("input.txt", "r")
sys.stdout = open("output.txt", "w")
a,b = map(int , input().split())
tong = a+b
hieu = a-b
tich = a*b
thuong = a//b
du = a%b
print('tong: ', tong ,end = '\n')
print('hieu: ', hieu, end = '\n')
print('tich: ', tich, end = '\n')
print('thuong: ', thuong, end = '\n')
print('du: ', du, end = '\n')