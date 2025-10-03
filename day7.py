import psycopg2
def create():
    con=psycopg2.connect(database='office',user='postgres',password='2539',host='localhost',port='5432')
    cursor=con.cursor()
    cursor.execute('''create table department (name text,id int,date DATE default current_timestamp);''')
    print ("database created")
    con.commit()
    con.close()
#create()

def add():
    con=psycopg2.connect(database='office',user='postgres',password='2539',host='localhost',port='5432')
    cursor=con.cursor()
    cursor.execute('''insert into department(name,id) values ('accounting',3)''')
    print("row has been added")
    con.commit()
    con.close()
#add()

def fetch():
    con = psycopg2.connect(database='office', user='postgres', password='2539', host='localhost', port='5432')
    cursor = con.cursor()
    cursor.execute('''select * from department''')
    r=cursor.fetchall()
    for i in r:
        print (i)
    con.commit()
    con.close()
fetch()

def useradd():
    con=psycopg2.connect(database='office',user='postgres',password='2539',host='localhost',port='5432')
    cursor=con.cursor()
    name=input('enter the department name:- ')
    id=input('enter the department id:- ')
    cursor.execute(f'''insert into department(name,id) values ('{name}',{id})''')
    print("row has been added")
    con.commit()
    con.close()

#useradd()
