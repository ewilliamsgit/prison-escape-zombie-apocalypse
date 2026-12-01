print("You've just woken up in an open jail cell...\nThe alarms are blaring and you hear scratching outside your walls...\n")
print("Just as you're about to open the cell door, you see a guard running from... ZOMBIES!!!\nLooks like you're in a zombie apocalypse!\n")
print("After some pondering, you decide that there's only three logical situations where you survive:\n")
path_choice=input("A).Look for your own way out!\n\nB).Call out to your cellmate for help!\n\nC).Go to the security room to gather weapons and supplies!\nWhich option do you choose? (Enter A, B, or C): \n")

while path_choice not in ("A", "B", "C"):
    path_choice=input("Please enter either A, B, or C\n")
