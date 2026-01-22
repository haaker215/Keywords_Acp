def due_amount(total,paid):
    due = total - paid
    return due
total = int(input("Enter The Total Bill: "))
paid = int(input("Enter The Amount Paid: "))
print("Due Amount",due_amount(total,paid))