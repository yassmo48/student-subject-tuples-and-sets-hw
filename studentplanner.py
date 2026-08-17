student1=("maha", "london", 9,"high school")
print("student name", student1[0])
print("student school", student1[-1])
print("student grade", student1[2])

subjects={"biology", "chemistry", "physics", "maths", "history", "rs", "geography"}

week1={"chemistry",  "history", "geography", "rs"}

week2={"physics", "rs", "maths", "biology" }

all_subjects= week1.union(week2)
common= week1.intersection(week2)
only_week1= week1.difference(week2)
unique_to_each=week1.symmetric_difference(week2)


print("all subjects", all_subjects)
print("common subjects", common)
print("only in week1", only_week1)
print("unique", unique_to_each)