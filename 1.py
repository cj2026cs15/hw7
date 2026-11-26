#campus maker challenge
#challenge and submissions txt

#read records

#challenge: challenge_code | passing_score
#submissions: team_code | challenge_code | score
#challenge_file_postfix = input()
#submissions_file_postfix = input()
challenge_file_postfix = 'challenge_catalog.txt'
submissions_file_postfix = 'submissions.txt'
challenge_file = "C:\\my_everything\\uni\\courses\\Programming\\hw7\\"+ challenge_file_postfix
submissions_file = "C:\\my_everything\\uni\\courses\\Programming\\hw7\\" + submissions_file_postfix

#get passing_scores
f = open(challenge_file, 'r')
passing_scores = dict()
for line in f:
    line = line.strip()
    #skip blank lines
    if line == '' or line == '\n':
        continue
    #skip comment lines
    if line.startswith('#'):
        continue
    challenge_code, passing_score = line.split('|')
    challenge_code = challenge_code.strip()
    passing_score = passing_score.strip()
    passing_score = int(passing_score)
    passing_scores.update({challenge_code:passing_score})

#get scores_dict
f = open(submissions_file, 'r')
score_dict = dict() #key:value = (team, submission):highest score
for line in f:
    line = line.strip()
    
    #skip blank lines
    if line == '' or line == '\n':
        continue
    if line.startswith('#'):
        continue
    team_code, challenge_code, score = line.split('|')
    team_code = team_code.strip()
    challenge_code = challenge_code.strip()
    score = score.strip()
    score = int(score)
    team_submission = (team_code, challenge_code)
    
    #skip if challenge code not in catalog
    if challenge_code not in passing_scores.keys():
        continue

    #analyze: team highest score

    if team_submission not in score_dict.keys(): #case: hasn't encountered this team and submission combination before
        score_dict.update({team_submission:score})
    elif score > score_dict.get(team_submission): #case: score is higher than previous score
        score_dict[team_submission] = score
        
    #score_dict: (team, submission):highest score

#analyze: count how many challenges passed

#get how many challenges each team has passed
pass_dict = dict() #key:value = team:# of challenges passed
for team_submission, score in score_dict.items():
    team_code = team_submission[0]
    challenge_code = team_submission[1]
    if score >= passing_scores[challenge_code]: #if score passes requirement
        pass_dict[team_code] = pass_dict.get(team_code,0)+1
    elif team_code not in pass_dict.keys():
        pass_dict.update({team_code:0})

#print (1): highest scores sorted first by team name alphabetical order, then challenge name alphabetical order
    #lesson learned: sorted(dictionary) sorts and returns the sorted list of the keys of the dictionary in ascending order, leaving the original dictionary unchanged 
    #continued: how python sorted(list of tuples) sorts the tuples: element by position, from left to right, only moves right when the element has no difference, in ascending order

for key in sorted(score_dict):
    team, challenge = key
    print(team, challenge, score_dict[key])

#print (2): challenges passed by highest value
for team_code, score in sorted(pass_dict.items(), key = lambda x:x[1], reverse = True): #sorted... returns a list of tuples. 
    print(team_code,str(score))


        
        
        
    
    
    
    
    

