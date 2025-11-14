from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.core.mail import send_mail
from django.conf import settings
from django.core.files.storage import  FileSystemStorage
from django.conf.urls.static import static
import datetime
import mysql.connector as mcdb 
from django.contrib import messages
conn=mcdb.connect(host="localhost",user="root",passwd="",database="sdp2")
print("Succssfully connected to database")

cur=conn.cursor()

def signuppageview(request):
    return render(request,'user/signup.html')

def forgotpasswordpageview(request):
    return render(request,'user/forgotpassword.html')

def contactuspageview(request):
    return render(request,'user/contact-us.html')

def loginpageview(request):
    return render(request,'user/login.html')

def homepageview(request):
    return render(request,'user/home.html')

def aboutpageview(request):
    return render(request,'user/about.html')

def shoppageview(request):
    cur.execute("select * from tbl_subcategory")
    sdata= cur.fetchall()
    cur.execute("select * from tbl_product")
    mydata= cur.fetchall()
    return render(request,'user/shop.html',{'mydata':mydata,'sdata':sdata})

def shoppageviewfilter(request,id):
    cur.execute("select * from tbl_subcategory")
    sdata= cur.fetchall()
    cur.execute("select * from tbl_product where subcategory_id ='{}'".format(id))
    mydata= cur.fetchall()
    return render(request,'user/shop.html',{'mydata':mydata,'sdata':sdata})

def detailspageview(request,id):
    cur.execute("select * from tbl_product where product_id={}".format(id))
    data= cur.fetchone()
    return render(request,'user/details.html',{'mydata':data})
    

def cartpageview(request):
    return render(request,'user/cart.html')

def contactpageview(request):
    return render(request,'user/contact.html')

#session [creare,dispaly,delete]
def sessioncreate(request):
    request.session['user']="Khushi"
    return HttpResponse("Session Created.")

def sessiondisplay(request):
    if(request.session.has_key('user')):
        name=request.session['user']
        return HttpResponse("Session Value is " +name)
    else:
        return HttpResponse("Session not Created")
    
def sessiondelete(request):
    if(request.session.has_key('user')):
        del request.session['user']
        return HttpResponse("session Deleted")
    else:
        return HttpResponse("Session not present")
    
#mail
def mailsenddemo(request):
    subject='Django Mail Demo'
    message='Hello How are you?'
    email_from=settings.EMAIL_HOST_USER
    recipient_list=['khushipatel08679@gmail.com',]
    send_mail(subject,message,email_from,recipient_list)
    return HttpResponse("Mail sent")

#dynamic mail send
def mailsendprocess(request):
    subject = request.POST['txt2']
    message = request.POST['txt3']
    recipient_list = [request.POST['txt1'],]
    email_from=settings.EMAIL_HOST_USER
    send_mail(subject,message,email_from,recipient_list)
    return HttpResponse("Mail sent")



# user-login
def userloginpageview(request):
    return render(request,'user/user-login.html')

def loginpageprocess(request):
    uemail=request.POST['txt1']
    upassword=request.POST['txt2']
    cur.execute("select * from `tbl_customer` where `cust_email`='{}' and `cust_password`='{}'".format(uemail,upassword))
    data=cur.fetchone()
    if data is not None:
        if len(data) > 0:
            user_db_id=data[0]
            user_db_email=data[2]
            request.session['user_id']=user_db_id
            request.session['user_email']=user_db_email
            response=redirect(userhome)
            response.set_cookie('user_id',user_db_id)
            response.set_cookie('user_email',user_db_email)
            return response
        else:
            messages.success(request,'Login Failed!')
            return render(request,'user/user-login.html')
    messages.success(request,'Login Failed!')
    return render(request,'user/user-login.html')

#registration(signup)
def signuppageprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    txt5=request.POST['txt5']
    cur.execute("insert into tbl_customer(cust_name,cust_email,cust_password,phone_no,cust_address)values('{}','{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4,txt5))
    conn.commit()
    messages.success(request,"Account created successfully!")
    return redirect(signuppageview)

#logout
def userlogout(request):
    del request.session['user_email']
    del request.session['user_id']
    response = redirect(loginpageview)
    response.delete_cookie('user_id')
    response.delete_cookie('user_email')
    return response

#user-home
def userhome(request):
    if 'user_email' in request.COOKIES and request.session.has_key('user_email'):
        admin_emails=request.session['user_email']
        admin_emailc=request.COOKIES['user_email']
        print("session Email is "+ admin_emails)
        print("Cookie Email is "+ admin_emailc)
        return render(request,'user/userhome.html')
    else:
        return redirect(userloginpageview)  

#change-password
def changepassword(request):
    return render(request,'user/changepassword.html')

def changepasswordprocess(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        user_id = request.session['user_id']
        opass = request.POST['opass']
        npass = request.POST['npass']
        cpass = request.POST['cpass']
        cur.execute("select * from tbl_customer where cust_id={}".format(user_id))
        db_data = cur.fetchone()
        if db_data is not None:
            if len(db_data) > 0:
                oldpassword_db = db_data[3]
                print(oldpassword_db)
                print(opass)
                if opass == oldpassword_db:
                    if npass != cpass:
                        messages.success(request,'New and confirm Password not Matched')
                        return render(request,'user/changepassword.html')
                    else:
                        cur.execute("update tbl_customer set cust_password = {} where cust_id = {}".format(npass,user_id))
                        conn.commit()
                        messages.success(request,'Password change sucessfully')
                        return render(request,'user/changepassword.html')
                else:
                    messages.success(request,'Old Password not matched')
                    return render(request,'user/changepassword.html')
            else:
                redirect(userloginpageview)
        else:
            redirect(userloginpageview)
    else:
        redirect(userloginpageview)

#forgot password
def userforgotpageview(request):
    return render(request,'user/user-forgot.html')

def forgotpageprocess(request):
    uemail = request.POST['txt1']
    print("aayu")
    cur.execute("select * from `tbl_customer` where `cust_email`='{}'".format(uemail))
    data=cur.fetchone()
    if data is not None:
        if len(data) > 0:
            user_db_password=data[3]
            subject='Forgot Password'
            message="Hi Password is " +user_db_password + " Do Login"
            email_from=settings.EMAIL_HOST_USER
            recipient_list=[uemail]
            send_mail(subject,message,email_from,recipient_list)
            messages.success(request,'Mail Sent')
        else:
            return render(request,'user/user-login.html')
    return render(request,'user/user-login.html')

#contact-us
def contactpageprocess(request):
    fname=request.POST['txt1']
    uemail=request.POST['txt2']
    subject=request.POST['txt3']
    phonenumber=request.POST['txt4']
    subject='Contact Us from  Website'
    message= 'fname : ' + fname + ' uemail : ' + uemail + ' phonenumber : ' + phonenumber
    email_from=settings.EMAIL_HOST_USER
    recipient_list= ["khushipatel08679@gmail.com"]
    send_mail(subject,message,email_from,recipient_list)
    messages.success(request,'Mail Sent')
    return render(request,'user/contact-us.html')

# cart [view,add,remove]
def cartview(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        user_id = request.session['user_id']
        cur.execute(""" select tbl_cart.cart_id,
                        tbl_product.product_name,
                        tbl_product.product_price,
                        tbl_product.image_path,
                        tbl_cart.qty,
                        tbl_cart.product_id,
                        tbl_product.product_price * tbl_cart.qty AS tot_price_times_qty
                        from tbl_product
                        inner join tbl_cart on (tbl_product.product_id = tbl_cart.product_id) where tbl_cart.cust_id = {}
                        """.format(user_id))
        data = cur.fetchall()
        print(list(data))
        total = sum(i[6] for i in data)  # Output: 15
        return render(request,'user/cart.html',{'product':data,'total':total})
    else:
        return redirect(userloginpageview)

def addtocart(request,id):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        pid= id
        qty=1
        user_id=request.session['user_id']
        cur.execute("INSERT INTO tbl_cart(`qty`,`cust_id`,`product_id`) VALUES ('{}','{}','{}')".format(qty,user_id,pid))
        conn.commit()
    return redirect(cartview)

def updatecart(request,id):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        qty = request.POST['qty']
        cur.execute("update tbl_cart set qty ='{}' where cart_id  ='{}'".format(qty,id))
        conn.commit()
        messages.success(request,'Cart Updated successfully!')
        return redirect(cartview)
    return redirect(userloginpageview)

def cartremove(request,id):
    print('------')
    print(id)
    cur.execute("delete from tbl_cart where `cart_id`    = {}".format(id))
    conn.commit()
    return redirect(cartview)
   
#place order
def placeorder(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        order_date = datetime.datetime.now().strftime ("%d-%m-%Y")
        order_status = "Pending"
        userid = request.session['user_id']
        payment_method = "COD"
        cur.execute("INSERT INTO tbl_order(order_date,order_status,cust_id,payment_method) VALUES ('{}','{}','{}','{}')".format(order_date,order_status,userid,payment_method))
        conn.commit()

        orderid = cur.lastrowid
        #Order details
        address = request.POST['saddress']
        name = request.POST['sname']
        cur.execute("INSERT INTO tbl_delivery(delivery_date,delivery_status,delivery_address,order_id,delivery_name) VALUES ('{}','{}','{}','{}','{}')".format(order_date,order_status,address,orderid,name))
        conn.commit()


        uid = request.session['user_id']
        cur.execute(''' SELECT
              tbl_cart.product_id
            , tbl_product.product_price
            , tbl_cart.qty
            FROM
            tbl_product
            INNER JOIN tbl_cart 
                ON (tbl_product.product_id = tbl_cart.product_id) WHERE tbl_cart.cust_id = {}'''.format(uid))
        data = cur.fetchall()
        for i in data:
            oid = orderid
            pid=i[0]
            pqty = i[2]
            pprice = i[1]
           
            cur.execute("INSERT INTO  tbl_order_item(quantity,price,order_id,product_id) VALUES ('{}','{}','{}','{}')".format(pqty,pprice,oid,pid))
            conn.commit()
        cur.execute("delete from tbl_cart where cust_id = '{}' ".format(uid))
        conn.commit()
        return redirect(thanks)
    else:
        return redirect(userloginpageview)

def checkout(request):
    return  render(request,'user/checkout.html')
#thankyou [html page]
def thanks(request):
    return render(request,'user/thanks.html')

#order detais & views
def orderdetails(request):
    return render(request,'user/orderdetails.html')

def orderview(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        user_id = request.session['user_id']
        #cur.execute("Select * from tb_feedback")
        cur.execute('''select * from tbl_order where cust_id  = '{}' '''.format(user_id))
        data = cur.fetchall()
        print(list(data))
        return render(request, 'user/orderview.html', {'mydata': data})
    else:
        return redirect(userloginpageview)

def orderdetailsview(request,id):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        #cur.execute("Select * from tb_feedback")
        cur.execute('''SELECT
                    tbl_order_item.orderitem_id
                     , tbl_order_item.order_id
                     , tbl_product.product_name
                     , tbl_product.image_path
                     , tbl_order_item.quantity
                     , tbl_order_item.price
                    ,tbl_order_item.price * tbl_order_item.quantity AS tot_price_times_qty

                     FROM
                     tbl_product
                     INNER JOIN tbl_order_item 
                    ON (tbl_product.product_id = tbl_order_item.product_id) WHERE tbl_order_item.order_id =  '{}'
                     '''.format(id))
        data = cur.fetchall()
        print(list(data))
        total = sum(i[6] for i in data)  # Output: 15
        return render(request, 'user/orderdetails.html', {'mydata': data,'total':total})
    else:
        return redirect(userloginpageview)
    
def orderremove(request,id):
    print('------')
    print(id)
    cur.execute("update tbl_order set order_status='cancel'where `order_id`    = {}".format(id))
    conn.commit()
    return redirect(orderview)
    
#feedback , feedback-view
def addfeedbackpageview(request):
    return render(request,'user/addfeedback.html')

def addfeedbackpageprocess(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        tdate = datetime.datetime.now().strftime ("%d-%m-%Y")
        user_id=request.session['user_id']
        txt1  = request.POST['txt1']
        cur.execute("INSERT INTO tbl_feedback(`details`,`cust_id`,`fdate`) VALUES ('{}','{}','{}')".format(txt1,user_id,tdate))
        conn.commit()
    return redirect(addfeedbackpageview)


def feedbackview(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):

        user_id = request.session['user_id']
        #cur.execute("Select * from tb_feedback")
        cur.execute('''select * from tbl_feedback 
         where cust_id  = '{}'
        '''.format(user_id))
        data = cur.fetchall()
        print(list(data))
        return render(request, 'user/viewfeedback.html', {'mydata': data})
    else:
        return redirect(userloginpageview)
    
def removefeedback(request,id):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        cur.execute(" delete from tbl_feedback  where Feedback_id ='{}'".format(id))
        conn.commit()
        messages.success(request,'Feedback removed successfully')
        return redirect(feedbackview)
    return redirect(userloginpageview)
    
#add table-booking, view-tablebooking
def addtablebookingpageview(request):
    return render(request,'user/addtablebooking.html')

def addtablebookingpageprocess(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        tdate = datetime.datetime.now().strftime ("%d-%m-%Y")
        user_id=request.session['user_id']
        txt1  = request.POST['txt1']
        txt2  = request.POST['txt2']
        txt3  = request.POST['txt3']
        txt4  = request.POST['txt4']
        bstatus = "Pending"
        
        cur.execute("INSERT INTO tbl_tabelbooking(`tbooking_date`,`tbooking_time`,`num_of_guest`,`tbooking_status`,`cust_id`,`personal_request`) VALUES ('{}','{}','{}','{}','{}','{}')".format(txt1,txt2,txt3,bstatus,user_id,txt4))
        conn.commit()
    return redirect(addtablebookingpageview)
 
def tablebookingview(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):

        user_id = request.session['user_id']
        #cur.execute("Select * from tb_feedback")
        cur.execute('''select * from tbl_tabelbooking 
         where cust_id  = '{}'
        '''.format(user_id))
        data = cur.fetchall()
        print(list(data))
        return render(request, 'user/viewtablebooking.html', {'mydata': data})
    else:
        return redirect(userloginpageview)
    
def tableremove(request,id):
    print('------')
    print(id)
    cur.execute("update tbl_tabelbooking set tbooking_status='cancel'where `tbooking_id`    = {}".format(id))
    conn.commit()
    return redirect(tablebookingview)


#add hall-booking, view-hallbooking
def addhallbookingpageview(request):
    cur.execute("select * from tbl_event")
    sdata= cur.fetchall()
    return render(request,'user/addhallbooking.html',{'sdata':sdata})



def addhallbookingprocess(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        tdate = datetime.datetime.now().strftime ("%d-%m-%Y")
        user_id=request.session['user_id']
        txt1  = request.POST['txt1']
        txt2  = request.POST['txt2']
        txt3  = request.POST['txt3']
        txt4  = request.POST['txt4']
        bstatus = "Pending"
        
        cur.execute("INSERT INTO tbl_hallbooking(`hbooking_date`,`hbooking_time`,`num_of_guest`,`hbooking_status`,`cust_id`,`event_id`) VALUES ('{}','{}','{}','{}','{}','{}')".format(txt1,txt2,txt3,bstatus,user_id,txt4))
        conn.commit()
    return redirect(addhallbookingpageview)

def hallbookingview(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):

        user_id = request.session['user_id']
        #cur.execute("Select * from tb_feedback")
        cur.execute('''select * from tbl_hallbooking 
         where cust_id  = '{}'
        '''.format(user_id))
        data = cur.fetchall()
        print(list(data))
        return render(request, 'user/viewhallbooking.html', {'mydata': data})
    else:
        return redirect(userloginpageview)
    
def hallremove(request,id):
    print('------')
    print(id)
    cur.execute("update tbl_hallbooking set hbooking_status='cancel'where `hbooking_id`    = {}".format(id))
    conn.commit()
    return redirect(hallbookingview)


# invoice
def invoicepageview(request,id):
    cur.execute('''SELECT
    `tbl_order`.`order_id`
    , `tbl_order`.`order_date`
    , `tbl_order`.`order_time`
    , `tbl_order`.`total_amount`
    , `tbl_order`.`payment_method`
    , `tbl_order`.`order_status`
    , `tbl_customer`.`cust_name`
    , `tbl_customer`.`cust_email`
    , `tbl_customer`.`phone_no`
    , `tbl_customer`.`cust_address`
    
FROM
    `tbl_customer`
    INNER JOIN `tbl_order` 
        ON (`tbl_customer`.`cust_id` = `tbl_order`.`cust_id`) WHERE  `tbl_order`.`order_id` = '{}' '''.format(id))
    data=cur.fetchone()
    
    cur.execute('''SELECT
    `tbl_order_item`.`orderitem_id`
    , `tbl_product`.`product_name`
    , `tbl_order_item`.`quantity`
    , `tbl_order_item`.`price`
    ,tbl_order_item.price * tbl_order_item.quantity AS tot_price_times_qty

FROM
    `tbl_product`
    INNER JOIN `tbl_order_item` 
        ON (`tbl_product`.`product_id` = `tbl_order_item`.`product_id`) WHERE  `tbl_order_item`.`order_id` = '{}' '''.format(id))
    data1=cur.fetchall()
    total = sum(i[4] for i in data1)

    return render(request,'user/invoice.html',{'data':data,'data1':data1,'total':total})
# Create your views here.
 
def viewpackages(request):
    cur.execute("select * from tbl_packge")
    sdata= cur.fetchall()
    return render(request,'user/viewpackages.html',{'mydata':sdata})

def addcustpackage(request,id):
    return render(request,'user/addcustpackage.html')

def addcustpackageprocess(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        tdate = datetime.datetime.now().strftime ("%d-%m-%Y")
        user_id=request.session['user_id']
        txt1  = request.POST['txt1']
        txt2  = request.POST['txt2']
        txt3  = request.POST['txt3']
        txt4  = request.POST['txt4']
        bstatus = "Pending"
        
        cur.execute("INSERT INTO tbl_custpackage(`custpack_date`,`custpack_time`,`no_of_person`,`custpack_status`,`cust_id`,`details`) VALUES ('{}','{}','{}','{}','{}','{}')".format(txt1,txt2,txt3,bstatus,user_id,txt4))
        conn.commit()
    return redirect(viewpackages)