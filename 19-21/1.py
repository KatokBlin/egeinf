# def f(a,b,n,m):
#     if n>m: return False
#     if a+b>=121:
#         if n%2==0:
#             return True
#         else:
#             return False
#     ku=[f(a+3,b,n+1,m),f(a,b+3,n+1,m),f(a*2,b,n+1,m),f(a,b*2,n+1,m)]
#     if n%2==0:
#         return any(ku)
#     else:
#         return any(ku)
# for s in range(1,106):
#     if f(15,s,0,2):
#         print(s)


# def f(a,b,n,m):
#     if n>m: return False
#     if a+b>=121:
#         if n==1:
#             return False
#         if n%2!=0:
#             return True
#         else:
#             return False
#     ku=[f(a+3,b,n+1,m),f(a,b+3,n+1,m),f(a*2,b,n+1,m),f(a,b*2,n+1,m)]
#     if n%2==0:
#         return any(ku)
#     else:
#         return all(ku)
# for s in range(1,106):
#     if f(15,s,0,3):
#         print(s)


# def f(a,b,n,m):
#     if n>m: return False
#     if a+b>=121:
#         if n%2==0:
#             return True
#         else:
#             return False
#     ku=[f(a+3,b,n+1,m),f(a,b+3,n+1,m),f(a*2,b,n+1,m),f(a,b*2,n+1,m)]
#     if n%2==0:
#         return all(ku)
#     else:
#         return any(ku)
# for s in range(1,106):
#     if not f(15,s,0,2) and f(15,s,0,4):
#         print(s)

