exercise_goal=(input ("exercise goal in hours:"))
print (exercise_goal)
ExerciseOnMonday=(input ("exercise hours on Monday:"))
ExerciseOnTuesday=(input ("exercise hours on Tuesday:"))
ExerciseOnWednesday=(input ("exercise hours on Wednesday:"))
ExerciseOnThursday=(input ("exercise hours on Thursday:"))
ExerciseOnFriday=(input ("exercise hours on Friday:"))
ExerciseOnSaturday=(input ("exercise hours on Saturday:"))
ExerciseOnSunday=(input ("exercise hours on Sunday:"))

exercise_hours=(ExerciseOnMonday+ExerciseOnTuesday+ExerciseOnWednesday+ExerciseOnThursday+ExerciseOnFriday+ExerciseOnSaturday+ExerciseOnSunday)
calculate_total(exercise_hours)
print (exercise_hours)
exercise_amount=exercise_hours
def evaluate_exercise_goal(exercise_goal,exercise_amount):
    if {exercise_goal} <= {exercise_amount}: 
      print ("Goal Reached")
    else:
      print ("Goal Not Reached")

