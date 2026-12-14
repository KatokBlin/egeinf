# #накопление строки
# s=open('24_33415.txt').readline()
# m=10**6
# c=''
# k=0
# for r in range(len(s)):
#     c+=s[r]
#     if c[-2:]=='BC':
#         k+=1
#     while k>=3000:
#         m=min(m,len(c))
#         if c[:2]=='BC':
#             k-=1
#         c=c[1:]
# print(m)

#двойной указатель
# s=open('24_33415.txt').readline()
# m=10**6
# l=0
# k=0
# for r in range(1,len(s)):
#     if s[r-1]+s[r]=='BC':
#         k+=1
#     while k==3000:
#         m=min(m,r-l+1)
#         if s[l]+s[l+1]=='BC':
#             k-=1
#         l+=1
# print(m)
