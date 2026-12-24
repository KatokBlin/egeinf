# def f(a,n,m):
#     if n>m:
#         return False
#     if a<=221:
#         if n%2==0:
#             return True
#         else:
#             return False
#     ku=[f(a-2,n+1,m),f(a-5,n+1,m),f(a//2,n+1,m)]
#     if n%2==0:
#         return all(ku)
#     else:
#         return any(ku)
# for s in range(222,1000):
#     if f(s,0,2):
#         print(s)


# def f(a,n,m):
#     if n>m:
#         return False
#     if a<=221:
#         if n==1:
#             return False
#         if n%2!=0:
#             return True
#         else:
#             return False
#     ku=[f(a-2,n+1,m),f(a-5,n+1,m),f(a//2,n+1,m)]
#     if n%2!=0:
#         return all(ku)
#     else:
#         return any(ku)
# for s in range(222,1000):
#     if f(s,0,3):
#         print(s)


# def f(a,n,m):
#     if n>m:
#         return False
#     if a<=221:
#         if n%2==0:
#             return True
#         else:
#             return False
#     ku=[f(a-2,n+1,m),f(a-5,n+1,m),f(a//2,n+1,m)]
#     if n%2==0:
#         return all(ku)
#     else:
#         return any(ku)
# for s in range(222,1000):
#     if not f(s,0,2) and f(s,0,4):
#         print(s)
