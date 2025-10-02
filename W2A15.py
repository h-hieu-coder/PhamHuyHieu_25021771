import sys 
sys.stdin = open("input.txt", "r")
sys.stdout = open("output.txt", "w")
n = int(input())
print(6*n*(n-1)+1)