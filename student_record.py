'''Students Marks Record
Feature:1.Add student name and mark
        2.view
        3.Find
        4.Exit'''
record = []
while True:
    print('------Student Marks Record------')
    print('1.Add')
    print('2.View')
    print('3.Find')
    print('4.Exit')
    option = int(input('Enter One Option:'))
    if option == 1:
        name = input('Enter Student Name:')
        mark = float(input('Enter Student Mark:'))
        record.append((name,mark))
        print('Added Succesfull')
    elif option == 2:
        if not record:
            print('⚠️No Record Find')
        else:
            print('\n--------Student Records--------')
            for i,(name,mark) in enumerate(record,start=1):
                print(f'{i}.{name} - {mark}')
    elif option == 3:
        find_name = input('Enter name to find:')
        found = False
        for name,mark in record:
            if name.lower() == find_name.lower():
                print(f'{name} has {mark} marks.')
                found = True
                break
            if not found:
                print('Student not found')
    elif option == 4:
        print('Exiting... Thank you!')
        break
    else:
        print('Invalid option,please try again!')