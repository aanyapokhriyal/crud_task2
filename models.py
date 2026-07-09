from mysql_connection import get_connection
from datetime import date
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

def create_user_account(email, password):
      conn=get_connection()
      cursor=conn.cursor()
      query=""" select email from user_accounts where email= %s """
      cursor.execute(query,(email,))
      user = cursor.fetchone()
      if user:
        cursor.close()
        conn.close()
        return {"message": "Email Taken"}
      else:
        hashed_password = password_hash.hash(password)
        query=""" insert into user_accounts (email,hashed_password)
        values (%s,%s) """
        values=(email,hashed_password)
        cursor.execute(query,values)
        conn.commit()
        cursor.close()
        conn.close()
        return {"message": "Successful"}
      
def verify_user(email, password):
    conn=get_connection()
    cursor=conn.cursor(dictionary=True)
    query=""" select email,hashed_password,id  from user_accounts where email= %s """
    cursor.execute(query,(email,))
    user = cursor.fetchone()
    if user:
        if password_hash.verify(password, user["hashed_password"]):
            cursor.close()
            conn.close()
            return {"message": "Login successful", "id": user["id"],"message_type": "success"}
        else:
            cursor.close()
            conn.close()
            return {"message": "Invalid password","message_type": "error"}
    else:
        cursor.close()
        conn.close()
        return {"message": "User not found","message_type": "error"}
        
     

def insert_data(user_name,dob,course,phone):
    conn= get_connection()
    cursor= conn.cursor()

    query= """ insert into user_details (user_name,dob,course,phone)
    values (%s,%s,%s,%s) """

    values=(user_name,dob,course,phone)

    cursor.execute(query,values)
    conn.commit()
    cursor.close()
    conn.close()

def get_all_users():
        conn= get_connection()
        cursor= conn.cursor(dictionary=True)
        query= """select * from user_details"""
        cursor.execute(query)
        users = cursor.fetchall()
    
        cursor.close()
        conn.close()
        return users

def get_user_by_id(id):
      conn=get_connection()
      cursor=conn.cursor(dictionary=True)
      query=""" select * from user_details where id= %s """

      cursor.execute(query,(id,))
      user = cursor.fetchone()

      cursor.close()
      conn.close()
      return user
    
def update_user(id,user_name,dob,course,phone):
    conn=get_connection()
    cursor=conn.cursor()
    query="""update user_details set user_name=%s,dob=%s,course=%s,phone=%s 
    where id=%s """

    values=(user_name,dob,course,phone,id)

    cursor.execute(query,values)
    conn.commit() 
    print(cursor.rowcount) # Debug: should print 1 if a row was updated

    cursor.close()
    conn.close()
      
def delete_user(id):
      conn=get_connection()
      cursor=conn.cursor()
      query=""" delete from user_details where id= %s """
      cursor.execute(query,(id,))
      conn.commit()
      cursor.close()
      conn.close()

def is_valid_dob(dob: date) -> bool:
    today = date.today()
    
    if dob.year < 1926:
        return False
    if dob > today:
        return False
    
    age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    
    if age < 12:
        return False
    
    return True


      

