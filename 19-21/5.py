# def f(a,b,n,m):
#     if n>m: return False
#     if a+b>=45:
#         if n%2==0:
#             return True
#         else:
#             return False
#     ku=[f(a+b,b,n+1,m),f(a,b+a,n+1,m)]
#     if n%2==0:
#         return any(ku)
#     else:
#         return any(ku)
# for s in range(100):
#     if f(7,s,0,2):
#         print(s)


# def f(a,b,n,m):
#     if n>m: return False
#     if a+b>=45:
#         if n==1:
#             return False
#         if n%2!=0:
#             return True
#         else:
#             return False
#     ku=[f(a+b,b,n+1,m),f(a,b+a,n+1,m)]
#     if n%2==0:
#         return any(ku)
#     else:
#         return all(ku)
# for s in range(100):
#     if f(6,s,0,3):
#         print(s)


# def f(a,b,n,m):
#     if n>m: return False
#     if a+b>=45:
#         if n%2==0:
#             return True
#         else:
#             return False
#     ku=[f(a+b,b,n+1,m),f(a,b+a,n+1,m)]
#     if n%2==0:
#         return all(ku)
#     else:
#         return any(ku)
# for s in range(100):
#     if not f(s,s,0,2) and f(s,s,0,4):
#         print(s)
