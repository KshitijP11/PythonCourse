menus={'Breakfast':['Idli','Vada','Pongal'],
       'Lunch':['Dal-Chawal','Paratha-Subzi','Veg Thali'],'Dinner':['Khichdi','Dosa-Chutney','Rot-Daal']}

print(menus['Breakfast'][2])

for menu,name in menus.items():
    print(menu,":", name)

menus['Dinner'][2] = "Sabudana-Khichdi"

for menu,name in menus.items():
    print(menu,":", name)