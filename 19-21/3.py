# def f(a,b,n,m):
#     if n>m: return False
#     if a>=50 or b>=50:
#         if n%2==0:
#             return True
#         else:
#             return False
#     ku=[f(a+3,b,n+1,m),f(a,b+3,n+1,m),f(a*2,b,n+1,m),f(a,b*2,n+1,m)]
#     if n%2==0:
#         return all(ku)
#     else:
#         return any(ku)
# for s in range(28):
#     if f(22,s,0,2):
#         print(s)


# def f(a,b,n,m):
#     if n>m: return False
#     if a>=50 or b>=50:
#         if n==1:
#             return False
#         if n%2!=0:
#             return True
#         else:
#             return False
#     ku=[f(a+3,b,n+1,m),f(a,b+3,n+1,m),f(a*2,b,n+1,m),f(a,b*2,n+1,m)]
#     if n%2!=0:
#         return all(ku)
#     else:
#         return any(ku)
# for s in range(28):
#     if f(22,s,0,3):
#         print(s)


# def f(a,b,n,m):
#     if n>m: return False
#     if a>=50 or b>=50:
#         if n%2==0:
#             return True
#         else:
#             return False
#     ku=[f(a+3,b,n+1,m),f(a,b+3,n+1,m),f(a*2,b,n+1,m),f(a,b*2,n+1,m)]
#     if n%2==0:
#         return all(ku)
#     else:
#         return any(ku)
# for s in range(28):
#     if f(22,s,0,4) and not f(22,s,0,2):
#         print(s)
