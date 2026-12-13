def sum_scores_by_course(records):
 re = {}
 for course,score in records:
   if course in re:
    re[course] += score
   else:
    re[course] = score
 return re