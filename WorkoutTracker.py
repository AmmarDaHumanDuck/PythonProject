import json

def save_workouts():
    with open('workouts.json', 'w') as workout_file:
        json.dump(workout_list, workout_file, indent=4)
    print("Workouts saved to workouts.json")

def load_workouts():
    try: 
        with open('workouts.json', 'r') as workout_file:
            return json.load(workout_file)
    except (FileNotFoundError, json.JSONDecodeError):
        print("No saved workouts found. Starting with an empty workout list.")
        return []

print ("\nWelcome to the Python Fitness Tracker!\n")

workout_list = load_workouts()

def add_workouts():
    name = input("Enter workout name: ").strip().lower()
    reps = int(input("Enter reps: "))
    weight = int(input("Enter weight in kg: "))
    
    exercise = {'name':name, 'reps':reps, 'weight':weight}
    workout_list.append(exercise)
    save_workouts()

def view_workouts():
    if not workout_list:
            print("\nNo workouts recorded yet.\n")
            return
    for position ,exercise in enumerate(workout_list):
        print(f"{position + 1}. {exercise['name'].title()} -- {exercise['weight']}kg x {exercise['reps']} reps")
    

def total_volume(weight,reps):
    return weight * reps

def display_total_volume():
    if not workout_list:
            print("\nNo workouts recorded yet.\n")
            return
        
    for position ,exercise in enumerate(workout_list):
        print(f"{position + 1}. {exercise['name'].title()}: {total_volume(exercise['weight'], exercise['reps'])}kg volume")
    

def highest_volume():
    maximum_weight = 0
    maximum_name = ""
    
    if not workout_list:
        print("\nNo workouts recorded yet.\n")
        return
    for exercise in workout_list:
        if exercise['weight'] > maximum_weight:
            maximum_weight = exercise['weight']
            maximum_name = exercise['name']
    print(f"Your strongest workout is: {maximum_name.title()} @ {maximum_weight}kg ")
   
        
def display_personal_best():
    
    personal_best = {}
    
    if not workout_list:
            print("\nNo workouts recorded yet.\n")
            return
        
    for exercise in workout_list:
        if exercise['name'] not in personal_best:
            personal_best[exercise['name']] = exercise['weight']
        elif exercise['weight'] > personal_best[exercise['name']]:
            personal_best[exercise['name']] = exercise['weight']
        
    for exercise_name, best_weight in personal_best.items():       
        print(f"{exercise_name.title()} -- {best_weight}kg")
    

def delete_workout():
    if not workout_list:
        print("\nNo workouts recorded yet.\n")
        return

    view_workouts()

    try:
        delete_choice = int(input("Which workout would you like to delete? "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    if delete_choice < 1 or delete_choice > len(workout_list):
        print("Please select a number within the list.")
        return

    deleted_workout = workout_list.pop(delete_choice - 1)

    save_workouts()

    print(f"Workout {deleted_workout['name'].title()} has been deleted.")
        
 
while True:
    print ("\nPlease select an option from 1-7\n")
    print("1. Add workout \n2. View workouts \n3. Calculate total volume \n4. Find strongest lift \n5. Personal Best \n6. Delete Workout \n7. Exit")
    try: 
        choice = int(input("Choice: "))
    except ValueError:
        print("\nInvalid input. Please enter a number from 1-6.\n")
        continue
    
    if choice == 1:
        add_workouts()
        print("\nNew Workout Added!")
        
    elif choice == 2:
        view_workouts()
    
    elif choice == 3:
        display_total_volume()
        
    elif choice == 4:
        highest_volume()
        
    elif choice == 5:
        display_personal_best()
        
    elif choice == 6:
        delete_workout()
        
    elif choice == 7:
        
        print("\nThank you for using the Python Fitness Tracker! Goodbye!\n")
        break
    
    else:
        print("\nInvalid choice. Please select a valid option from 1-6.\n")
