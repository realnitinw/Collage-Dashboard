import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
df = pd.read_csv("Collage Data.csv")
Roasts = np.array(df["friends_roasts"])
Happiness = np.array(df["happiness"])
Assignments = np.array(df["assignments_pending"])
Sleep = np.array(df["sleep_hours"])
Money = np.array(df["money_spent"])
Attendance = np.array(df["attendance_percent"])
Work_Hours = np.array(df["work_hours"])
Burnout = (Work_Hours*1.5 + Assignments*2 - Sleep)
Burnoutscore = (Burnout - Burnout.min()) / (Burnout.max() - Burnout.min()) * 10
a = plt.figure(figsize=(18,10))
a.suptitle('Collage Life Dashboard — “Data Doesn’t Lie, Sleep Does” ', fontsize=16, fontweight='bold')
a1 = a.add_subplot(2,4,1)
a1.scatter(Roasts, Happiness, alpha=0.8, color="orange", s=80, edgecolor="black")
a1.set_xlabel("Roasts Count", fontsize=11)
a1.set_ylabel("Happiness", fontsize=11)
a1.set_title("Roasts vs Happiness ", fontsize=12, fontweight='bold')
a2 = a.add_subplot(2,4,2)
a2.bar(Assignments, Sleep, color="mediumpurple", edgecolor="black")
a2.set_xlabel("Assignments Pending", fontsize=11)
a2.set_ylabel("Sleep Hours", fontsize=11)
a2.set_title("Assignments vs Sleep — RIP Dreams ", fontsize=12, fontweight='bold')
a3 = a.add_subplot(2,4,3)
a3.scatter(Money, Happiness, color="gold", s=90, alpha=0.85, edgecolor="black")
a3.set_xlabel("Money Spent (₹)", fontsize=11)
a3.set_ylabel("Happiness", fontsize=11)
a3.set_title("Money vs Happiness — Retail Therapy ", fontsize=12, fontweight='bold')
a4 = a.add_subplot(2,4,4)
labels = ["Sleep", "Assignments", "Work", "Roasts", "Overthinking"]
Values = [
    df["sleep_hours"].mean(),
    df["assignments_pending"].mean(),
    df["work_hours"].mean(),
    df["friends_roasts"].mean(),
    np.random.uniform(2, 5)
]
a4.pie(Values, labels=labels, autopct="%1.1f%%", startangle=90,
       colors=["#9FE2BF", "#FF7F7F", "#FFBF00", "#A569BD", "#F5CBA7"],
       textprops={'fontsize': 9, 'fontweight': 'bold'},
       wedgeprops={"edgecolor": "black"})
a4.set_title("Where My Energy Goes ", fontsize=12, fontweight='bold')
a5 = a.add_subplot(2,4,5)
a5.scatter(Attendance, Happiness, color="deepskyblue", s=90, edgecolor="black")
a5.set_xlabel("Attendance (%)", fontsize=11)
a5.set_ylabel("Happiness", fontsize=11)
a5.set_title("Attendance vs Happiness 🎓", fontsize=12, fontweight='bold')
a6 = a.add_subplot(2,4,6)
a6.plot(Work_Hours, Sleep, color="green", marker="s", linewidth=2)
a6.set_xlabel("Work Hours", fontsize=11)
a6.set_ylabel("Sleep", fontsize=11)
a6.set_title("Work Hours vs Sleep — The Inverse Law ", fontsize=12, fontweight='bold')
a7 = a.add_subplot(2,4,7)
a7.bar(Assignments, Burnoutscore, color="crimson", edgecolor="black")
a7.set_xlabel("Assignments", fontsize=11)
a7.set_ylabel("Burnout Score", fontsize=11)
a7.set_title("Assignments vs Burnout ", fontsize=12, fontweight='bold')
a8 = a.add_subplot(2,4,8)
a8.plot(range(0,len(Burnoutscore+1)), Burnoutscore, color="red", marker="o", linewidth=2)
a8.tick_params(axis='x', rotation=45)
a8.set_xlabel("Date", fontsize=11)
a8.set_ylabel("Burnout", fontsize=11)
a8.set_title("Burnout Over Time ", fontsize=12, fontweight='bold')
plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig("Collage Life.png", dpi=300, bbox_inches='tight')
plt.show()
