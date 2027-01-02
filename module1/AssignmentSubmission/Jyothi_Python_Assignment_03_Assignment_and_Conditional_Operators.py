# Digital Wallet Balance Tracker
# A user starts with a wallet balance, receives money, spends money and gets a cashback.
# Take the opening wallet balance from the user.
# Take a salary credit and add it using += .
# Take shopping expense and subtract it using -= .
# Take cashback received and add it using += .
# Take electricity bill payment and subtract it using -= .
# Print the balance after every update and the final balance.

# opening_wallet_balance = float(input("Enter opening wallet balance: "))
# salary_credit = float(input("Enter salary credit: "))
# opening_wallet_balance+=salary_credit
# print("wallet balance after salary credit",opening_wallet_balance)
# shopping_expenses = float(input("Enter shopping expenses: "))
# opening_wallet_balance-=shopping_expenses
# print("wallet balance after shopping_expenses",opening_wallet_balance)
# cashback = float(input("Enter cashback: "))
# opening_wallet_balance+=cashback
# print("wallet balance after cashback",opening_wallet_balance)
# electricity_bill = float(input("Enter electricity bill: "))
# opening_wallet_balance-=electricity_bill
# print("wallet balance after electricity bill",opening_wallet_balance)
#
# Game Score Updater
# A player earns points, loses points and then receives a multiplier bonus.
# Take the player's starting score.
# Add points won in Level 1 using += .
# Subtract penalty points using -= .
# Add Level 2 points using += .
# Take a score multiplier such as 2 and update the score using *= .
# Print the score after each stage and the final score.

starting_score = int(input("Enter starting score: "))
level1_earned_points = int(input("Enter number of level1 earned points: "))
starting_score+=level1_earned_points
print("score after level1_earned_points",starting_score)
penalty_points = int(input("Enter penalty points: "))
starting_score-=penalty_points
print("score after penalty_points",starting_score)
level2_earned_points=int(input("Enter number of level2 earned points: "))
starting_score+=level2_earned_points
print("score after level2_earned_points",starting_score)
score_mult=int(input("Enter score multiplier: "))
starting_score*=score_mult
print("score after score_mult",starting_score)


