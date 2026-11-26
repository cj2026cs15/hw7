#read exchange_posts.txt
#file_postfix = input()
file_postfix = 'exchange_posts.txt'
file_name = "C:\\my_everything\\uni\\courses\\Programming\\hw7\\" + file_postfix

def print2(want_only, offer_only):
    if want_only =={}:
        print("WANT_ONLY -")
    else:
        print("WANT_ONLY ", end = '')
        for item in sorted(want_only):
            print(item, end=' ')
    
    print('')
    
    if offer_only == {}:
        print("OFFER_ONLY -")
    else:
        print("OFFER_ONLY ", end = '')
        for item in sorted(offer_only):
            print(item, end=' ')
    

f = open(file_name,'r')

#declare the variables used
count = dict() #key:value = book_code:(offer_count, want_count)
want_members = set() #(member, book)
offer_members = set() #(member, book)

for line in f:
    
    #clean the lines
    line = line.strip()
    if line.startswith('#') or line == '' or line == '\n':
        continue
    
    #parse data
    command, participant_code, book_code = line.split('|')
    command = command.strip()
    participant_code = participant_code.strip()
    book_code = book_code.strip()
    
    #add to dictionary and sets
    if command == 'OFFER':
        #check membership: each distinct pair (participant, book) gets at most 1 count
        if (participant_code,book_code) in offer_members: 
            continue
        
        #new pair (participant, book)
        offer_count, want_count = count.get(book_code, (0,0))
        count[book_code] = (offer_count + 1, want_count) #count: {book_code:(offer_count, want_count)}
        offer_members.add((participant_code, book_code))
        
    else:
        if (participant_code,book_code) in want_members:
            continue
        offer_count, want_count = count.get(book_code, (0,0))
        count[book_code] = (offer_count, want_count + 1) #count: {book_code:(offer_count, want_count)}
        want_members.add((participant_code, book_code))
    

#print (1) participant counts in format: <book_code> <offer_count> <want_count>
for book_code in sorted(count): #sorted(dict) returns the list of the keys in ascending order
    offer_count, want_count = count[book_code]
    print(book_code, offer_count, want_count)

#print (2) one-sided posts: WANT_ONLY <book_codes> or OFFER_ONLY <book_codes>
want_only = set()
offer_only = set()
for book_code in sorted(count):
    offer_count, want_count = count[book_code]
    if offer_count == 0: #this is enough, because obviously each book has been offered or wanted once
        want_only.add(book_code)
    elif want_count == 0:
        offer_only.add(book_code)
print2(want_only,offer_only)
