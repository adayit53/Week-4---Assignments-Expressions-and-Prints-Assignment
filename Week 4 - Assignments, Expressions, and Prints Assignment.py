# 1 Basic Assignment: Tracking Cheerleading Camp Name & Child
camper_name = "Victory" 
camp_name = "Insiring Cheer Program"
print("Camper:", camper_name, "| Camp:", camp_name)

# 2 List Of Assignment: Tracking Camp Attendance
[ week1, week2, week3, week4, week5, week6, week7] = ["Present", "Present", "Cancelled", "Present", "Rest", "Present", "Present"]
print("Attendance:",  week1, week2, week3, week4, week5, week6, week7)

# 3 Tuple Assignment: Assign Scores to Rehearsal Routines 
jump_score, cheervoice_score, pyramid_score = 9.2, 8.0, 9.5
print("Jump Score", jump_score, "| Cheer Voice Score:", cheervoice_score, "| Pyramid Score:", pyramid_score)

# 4 Multiple-Target Assignment: Assign Coach to Multiple Teams
team_hope_coach = team_strength_coach = "Coach Krystal"
print( "Team Hope Coach:", team_hope_coach, "| Team Strength Coach:", team_strength_coach)


# Augmented Assignment: Track Camp Expenses with Additional Fees
total_cost = 160 # registration fee
total_cost += 80 # unform fee add
total_cost += 50 # lunch & snacks
print("Total Camp Expenses: $", total_cost)

# Expression Statement: Calculate Average Performance Score
average_score = (jump_score + cheervoice_score + pyramid_score) / 3
print("Average Performance Score:", average_score)
