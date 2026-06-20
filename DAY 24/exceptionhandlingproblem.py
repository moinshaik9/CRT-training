
# # class InvalidMarksError(Exception):
# #     pass
# # try:
# #     marks = []
# #     for i in range(1, 6):
# #         mark = input(f"Enter marks for Subject {i}: ")
# #         try:
# #             mark = float(mark)
# #         except ValueError:
# #             raise ValueError("Non-numeric input is not allowed!")
# #         if mark < 0:
# #             raise InvalidMarksError("Marks cannot be negative!")
# #         if mark > 100:
# #             raise InvalidMarksError("Marks cannot exceed 100!")
# #         marks.append(mark)
# #     average = sum(marks) / 5
# #     if average >= 75:
# #         grade = "Distinction"
# #     elif average >= 60:
# #         grade = "First Class"
# #     elif average >= 40:
# #         grade = "Pass"
# #     else:
# #         grade = "Fail"
# #     print("\nAverage Marks:", average)
# #     print("Grade:", grade)
# # except Exception as e:
# #     print("Error:", e)





# class OutofStockError(Exception):
#     pass

# class PaymentFailedError(Exception):
#     pass

# class InvalidAddressError(Exception):
#     pass


# class Order:
#     def __init__(self, stock, payment_status, address):
#         self.stock = stock
#         self.payment_status = payment_status
#         self.address = address

#     def place_order(self):
#         try:
#             if self.stock <= 0:
#                 raise OutofStockError("Product unavailable")

#             if not self.payment_status:
#                 raise PaymentFailedError("Payment failed")

#             if self.address.strip() == "":
#                 raise InvalidAddressError("Invalid address")

#             print("Order placed successfully!")

#         except OutofStockError as e:
#             print("Error:", e)

#         except PaymentFailedError as e:
#             print("Error:", e)

#         except InvalidAddressError as e:
#             print("Error:", e)


# # Test
# o1 = Order(10, True, "Hyderabad")
# o1.place_order()

# o2 = Order(0, True, "Hyderabad")
# o2.place_order()

# o3 = Order(10, False, "Hyderabad")
# o3.place_order()

# o4 = Order(10, True, "")
# o4.place_order()
        
        
        '''A company wants a file analizer tool 
        the prohgram should accept:
        1. Accept filename from user
        handle:
        1. file not found
        2. permission denied
        3.empty file
        Display:
        number of lines
        number of words  
  