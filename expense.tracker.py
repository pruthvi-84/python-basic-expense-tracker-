import json
expenses = {}
item_id = 1
print('welcome to expence tracker.')
CATEGORY = ['food','transport','education','entertainment','others']

def load_expenses():
	global expenses, item_id
	try:
		with open('expense_tracker.json', 'r') as f:
			data = json.load(f)
			expenses = data['expenses']
			item_id = data['item_id']
	except FileNotFoundError:
		print('Starting fresh.')


def Add_expense():
	global expenses,item_id
	while True:
		category = input('what is the category of the item?')
		if category in CATEGORY:
			print('category of the item has been saved.')
			break
		else:
			print('please input a valid category.')
	while True:
		description = input('what is the items name?')
		if not description.replace(' ','').isalpha():
			print('please input a valid discription.')
		else:
			break
	while True:
		try:
			price = float(input('what is the price of the item?'))
			if price > 0:
				print('price of item is saved.')
				break
			else:
				print('the price of the item is invalid as it can not be negative.')
		except ValueError:
			print('please enter a valid price in integer.')
	expenses[item_id] = {'category' : category , 'description' : description , 'price' : price}
	item_id = item_id + 1

def View_all_expenses():
	if not expenses:
		print('there are no stored expenses.')
	else:
		for expense_id, data in expenses.items():
			print(f'\nitem id = {expense_id}.')
			print(f'   category = {data["category"]}')
			print(f'   description = {data["description"]}')
			print(f'   price = {data["price"]}')


def View_by_category():
	while True:
		category = input('what category exoenses do you wish to see.\nfrom food , entertainment , transport , education and others.')
		if category in CATEGORY:
			print(f'\ncategory = {category}.')
			for category in expense
	
	
load_expenses()
while True:
	try:
		T = int(input('please input the number of the operation you wish to do currently\n1.Add expenses\n2.View all expenses\n3.View expenses by category\n4.Delete an expense\n5.Show summary\n6.Save and exit\n->'))
		if 1 <= T <= 6:
			if T == 1:
				Add_expense()
			elif T == 2:
				View_all_expenses()
			elif T == 3:
				View_by_category()
			elif T == 4:
				pass
			elif T == 5:
				pass
			else:
				break
		else:
			print('please input a valid operation number.')
	except ValueError:
		print('please input a valid operation number from 1 to 6')
	