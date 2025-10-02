import sys 
sys.stdin = open("input.txt", "r")
sys.stdout = open("output.txt", "w")
a,b = map(int , input().split())
a = a+b 
b = a-b
a = a-b