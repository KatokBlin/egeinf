# def f(a,n,m):
#     if n>m:
#         return False
#     if a<=21:
#         if n%2==0:
#             return True
#         else:
#             return False
#     ku=[f(a-5,n+1,m),f(a//3,n+1,m)]
#     if n%2==0:
#         return all(ku)
#     else:
#         return any(ku)
# for i in range(22,1000):
#     if f(i,0,2):
#         print(i)
#70

# def f(a,n,m):
#     if n>m:
#         return False
#     if a<=21:
#         if n==1:
#             return False
#         if n%2!=0:
#             return True
#         else:
#             return False
#     ku=[f(a-5,n+1,m),f(a//3,n+1,m)]
#     if n%2!=0:
#         return all(ku)
#     else:
#         return any(ku)
# for i in range(22,1000):
#     if f(i,0,3):
#         print(i)
#71 212
