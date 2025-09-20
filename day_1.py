"""
 Challenge: Tell-about-yourself

Create a Python script that interacts with the user and generates a personalized self-introduction.

Your program should:
1. Ask the user for their name, college name, degree , goal, and favorite hobby.
2. Format this data into a self-introduction in interview.
3. Print the final paragraph in a clean and readable format.

Example:
If the user inputs:
  Name: Vivek
  College Name: xyz
  Degree: EEE
  Goal: I want to be in leadership position in 5yrs
  Hobby: xyz

Your script might output:
  "GM! My name is Vivek. I'm studying EEE in xyz college.
    My goal is I want to be in leadership position in 5yrs
    and My favorite sports is cricket."

Bonus:
- Add the current date to the end of the paragraph like: "Logged on: 2025-06-14"
- Wrap the printed message with a decorative border of stars (*)"""
import datetime

name = input("What is your name ? ").strip()
college_name = input("What's your college name ? ").strip()
degree = input("What's your degree ? ").strip()
goal = input("What's your goal? ").strip()
sports = input("WHat is your favourite sports? ").strip()

intro_message = (
    f"GM! my name is {name}, I'm studying {degree} in {college_name}. "
    f"My goal is  {goal} and My favorite sports is {sports}. "    
)


current_date = datetime.date.today().isoformat()
intro_message += f"\n Logged on: {current_date}"


border = "*" * 80
final_output = f"{border}\n{intro_message}\n{border}"

print("\n" + final_output)