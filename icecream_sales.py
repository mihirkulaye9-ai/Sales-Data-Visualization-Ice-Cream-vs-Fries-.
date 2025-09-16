import matplotlib.pyplot as plt

# Months
month_x = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

# Icecream sales
ice_y = [10000, 12500, 14500, 17000, 21500, 25700, 29300, 33450,  30700, 23500, 17890, 13500]

fry_y = [33900, 30800, 28700, 25400, 21400, 18200, 17100, 15200, 17300, 19100, 21500, 25900]

plt.plot(month_x, ice_y, linewidth=3, color ='Green', label='Icecream')
plt.plot(month_x, fry_y, linewidth=3, color ='Blue', label='Fries')

plt.title('Sales data from Jan-Dec')

plt.xlabel('Months')
plt.ylabel('Sales')
plt.grid()
plt.legend()
plt.show()