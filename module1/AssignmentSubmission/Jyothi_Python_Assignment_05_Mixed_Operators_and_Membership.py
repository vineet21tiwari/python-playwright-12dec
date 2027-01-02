# Smart Course Registration
# A training institute accepts registrations only for courses currently offered and only when the payment
# requirements are satisfied.
# 1. Create available_courses = ["python", "java", "sql", "playwright"].
# 2. Take course name, course fee and amount already paid from the user.
# 3. Calculate the remaining fee using course_fee - amount_paid.
# 4. Registration is successful only if the course is in available_courses AND amount_paid is at
# least 50% of the course fee.
# 5. If the course is valid but payment is insufficient, print how much more is needed to reach
# 50%.
# 6. If the course is not available, print Course not available.

# available_courses = ["python", "java", "sql", "playwright"]
# course_name= input("Enter course name: ")
# course_fee= float(input("Enter course fee: "))
# course_amount_already_paid = float(input("Enter course amount that is already paid: "))
# remaining_fee = course_fee-course_amount_already_paid
# print("remaining fee:",remaining_fee)
# minimum_fee_required = (0.5*course_fee)
# print("Minimum fee required: ",minimum_fee_required)
# if course_name in available_courses:
#         if course_amount_already_paid>=minimum_fee_required:
#          print("Registration is successful.")
#         else:
#             amount_needed = minimum_fee_required - course_amount_already_paid
#             print(amount_needed ,"is needed to reach 50%.")
# else:
#     print("Course not available.")

# Online Shopping Coupon Challenge
# An online store provides discounts based on cart value, membership and valid coupon codes.
# 1. Create valid_coupons = ["SAVE10", "SAVE20", "NEWUSER"].
# 2. Take item price, quantity, coupon code and membership type from the user.
# 3. Calculate subtotal = price * quantity.
# 4. If subtotal >= 5000 AND coupon is in valid_coupons, apply 20% discount.
# 5. Else if subtotal >= 3000 OR membership is premium, apply 10% discount.
# 6. Otherwise apply no discount. Print subtotal, discount amount and final bill.

valid_coupons = ["SAVE10", "SAVE20", "NEWUSER"]
item_price = float(input("Please enter the item price: "))
quantity = int(input("Please enter the quantity: "))
coupon_code = input("Please enter the coupon code: ")
membership_type = input("Please enter the membership type: ")
subtotal = item_price * quantity
if subtotal>=5000 and coupon_code in valid_coupons:
 discount = 0.20
elif subtotal>=3000 or membership_type == "premium":
    discount = 0.10
else:
    discount = 0.0
print("subtotal: ", subtotal)
print("discount amount =",subtotal*discount)
print("final bill =",subtotal-discount)