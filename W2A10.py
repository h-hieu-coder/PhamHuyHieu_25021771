import sys 
sys.stdin = open("input.txt", "r")
sys.stdout = open("output.txt", "w")
a,b,c = map(str , input().split())
print ( "Hi",c,",",b,"and",a,sep = " ")