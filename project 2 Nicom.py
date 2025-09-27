my_file=open('vgsales.csv','r')
all_lines=my_file.readlines()
for line in all_lines:
    a=line.split(',')
    game=str(a[1])
    na_sales=(a[6])
    eu_sales=(a[7])
    jp_sales=(a[8])
    global_sales=a[10]


    print(f"the average global sales for '{game}' is {global_sales}. {na_sales} from North america, '{eu_sales}' from europe and {jp_sales} from Japan.")
