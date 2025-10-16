mara_follows={'selin','elif','mürvet','yasemin','kübra','ekin','ep.y','cemal',
 'dilara','books','onedio','oğulcan','gamze','barbaros','ümit'  }

kübra_follows={'feyza','emre','mara','sezin','TTAGr','mürvet','ekin','honeyss',
'filiz','mete','servet','cemal','mehtap','dilara','BPTNEWS','oğulcan' }

same_person_they_folows= mara_follows.intersection(kübra_follows)
print(same_person_they_folows)

different_follow_up = mara_follows.difference(kübra_follows)
print(different_follow_up)

different_follow_ups=kübra_follows.difference(mara_follows)
print(different_follow_ups)

total_follow=kübra_follows.union(mara_follows)
print(total_follow)

total_follow=kübra_follows.union(mara_follows)
print(len(total_follow))

print(len(same_person_they_folows))

print(kübra_follows.symmetric_difference(mara_follows))

print(mara_follows.isdisjoint(kübra_follows))

print(kübra_follows.issuperset(mara_follows))

kübra_follows.difference_update(same_person_they_folows)
print(kübra_follows)
print(len(kübra_follows))

print(mara_follows.isdisjoint(kübra_follows))
print(len(mara_follows))

mara_s_blocked_ones= {'kübra','barbaros','mürvet'}
mara_follows.discard(mara_s_blocked_ones)

kübra_follows.add('mürvet')
mara_follows.__contains__(kübra_follows.symmetric_difference)

the_person_you_want_to_find= input(" find in the people Mara follows:")
the_person_you_want_to_find=the_person_you_want_to_find.lower()
if the_person_you_want_to_find in mara_follows:
    print(f"true { the_person_you_want_to_find.capitalize()}  means mara is following the person!")
else:
    print(f"false { the_person_you_want_to_find.capitalize()} means mara is not following the person!")
