from django.shortcuts import render,redirect
from django.core.files.storage import  FileSystemStorage
from django.conf.urls.static import static
from django.conf import settings
import mysql.connector as mcdb 
from django.http import HttpResponse
from django.core.mail import send_mail
from django.contrib import messages
from datetime import datetime
conn=mcdb.connect(host="localhost",user="root",passwd="",database="sdp2")
print("Succssfully connected to database")

cur=conn.cursor()


def myhome(request):
    return redirect('/user/shop')

def mydashboardpageview(request):
    return render(request,'admin/mydashboard.html')

def formpageview(request):
    return render(request,'form.html')

def adminpageview(request):
    return render(request,'admin.html')

def areapageview(request):
    return render(request,'area.html')

def customerpageview(request):
    return render(request,'customer.html')

def cartpageview(request):
    return render(request,'cart.html')


def staffpageview(request):
    return render(request,'staff.html')

def menupageview(request):
    return render(request,'menu.html')

def categorypageview(request):
    return render(request,'category.html')

def categorypagecategory1(request):
    return redirect(categorypageview)

def subcategorypageview(request):
    return render(request,'subcategory.html')

def productpageview(request):
    return render(request,'product.html')

def orderspageview(request):
    return render(request,'orders.html')

def orders_itempageview(request):
    return render(request,'orders_item.html')

def tablepageview(request):
    return render(request,'table.html')

def hallpageview(request):
    return render(request,'hall.html')

def hallbookingpageview(request):
    return render(request,'hallbooking.html')

def tablebookingpageview(request):
    return render(request,'tablebooking.html')

def tablebookingpagetbooking1(request):
    return redirect(tablebookingpageview)

def deliverypageview(request):
    return render(request,'delivery.html')

def custpackagepageview(request):
    return render(request,'custpackage.html')

def packagepageview(request):
    return render(request,'package.html')

def eventspageview(request):
    return render(request,'events.html')

def invoicepageview(request):
    return render(request,'invoice.html')

def paymentpageview(request):
    return render(request,'payment.html')

def feedbackpageview(request):
    return render(request,'feedback.html')

def loginpageview(request):
    return render(request,'login.html')

def signuppageview(request):
    return render(request,'signup.html')

def form5pageview(request):
    return render(request,'form5.html')

def form5pageprocces(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    cur.execute("INSERT INTO student(st_id,st_name,st_gender)VALUES('{}','{}','{}')".format(txt1,txt2,txt3))
    conn.commit()
    return redirect(form5pageview)

def formpageprocess(request):
   return redirect(formpageview)

def displaydata(request):
    cur.execute("SELECT *FROM student")
    data=cur.fetchall()
    print(list(data))
    return render(request,'display.html',{'mydata':data})

def deletedata(request,id):
    print("Delete is ",id)
    cur.execute("delete from student where st_id={}".format(id))
    conn.commit()
    return redirect(displaydata)

def editdata(request,id):
    print("Edit is ",id)
    cur.execute("select * from student where st_id={}".format(id))
    data=cur.fetchone()
    print(list(data))
    return render(request,'edit.html',{'mydata': data})

def updatedata(request):
    if request.method =='POST' :
        print(request.POST)
        txt1=request.POST["txt1"]
        txt2=request.POST["txt2"]
        txt3=request.POST["txt3"]
        cur.execute("update student set st_name ='{}',st_gender='{}' where st_id='{}'".format(txt2,txt3,txt1))
        conn.commit()
        return redirect(displaydata)
    else:
        return redirect(displaydata)
    
# add admin, display admin
def addadminpageview(request):
    cur.execute("select * from tbl_admin")
    adata= cur.fetchall()
    return render(request,'admin/add-admin.html',{'adata':adata})

# add area, display area
def addareapageview(request):
    cur.execute("select * from tbl_area")
    adata= cur.fetchall()
    return render(request,'admin/add-area.html',{'adata':adata})

def displayarea(request):
     return render(request,'admin/display-area.html')
    
# add product, display product
def addproductpageview(request):
    cur.execute("select * from tbl_subcategory")
    scdata= cur.fetchall()
    return render(request,'admin/add-product.html',{'scdata':scdata})

def displayproduct(request):
     return render(request,'admin/display-product.html')

#add category,display category
def addcategorypageview(request):
    cur.execute("select * from tbl_menu")
    mdata= cur.fetchall()
    return render(request,'admin/add-category.html',{'mdata':mdata})

def displaycategory(request):
     return render(request,'admin/display-category.html')

#display customer, add customer
def addcustomerpageview(request):
    return render(request,'admin/add-customer.html')

def displaycustomer(request):
     return render(request,'admin/display-customer.html')

#display custpackage , add custpackage
def displaycustpackage(request):
    return render(request,'admin/display-custpackage.html')

def addcustpackagepageview(request):
    cur.execute("select * from tbl_customer")
    cdata= cur.fetchall()
    cur.execute("select * from tbl_menu")
    mdata= cur.fetchall()
    return render(request,'admin/add-custpackage.html',{'cdata':cdata,'mdata':mdata})

#display cart
def displaycart(request):
     return render(request,'admin/display-cart.html')

def addcartpageview(request):
    cur.execute("select * from tbl_customer")
    cdata= cur.fetchall()
    cur.execute("select * from tbl_product")
    pdata= cur.fetchall()
    return render(request,'admin/add-cart.html',{'cdata':cdata,'pdata':pdata})

 #display delivery, add delivery
def displaydelivery(request):
     return render(request,'admin/display-delivery.html')

def adddeliverypageview(request):
     cur.execute("select * from tbl_order")
     odata= cur.fetchall()
     cur.execute("select * from tbl_area")
     adata= cur.fetchall()
     return render(request,'admin/add-delivery.html',{'odata':odata,'adata':adata})

#display event, add event
def displayevent(request):
     return render(request,'admin/display-event.html')

def addeventpageview(request):
     cur.execute("select * from tbl_packge")
     pdata= cur.fetchall()
     return render(request,'admin/add-event.html',{'pdata':pdata})

#display feedback, add feedback
def displayfeedback(request):
     return render(request,'admin/display-feedback.html')

def addfeedbackpageview(request):
    cur.execute("select * from tbl_customer")
    cdata= cur.fetchall()
    return render(request,'admin/add-feedback.html',{'cdata':cdata})

#display hall, add hall
def displayhall(request):
     return render(request,'admin/display-hall.html')

def addhallpageview(request):
    return render(request,'admin/add-hall.html')

#display hallbooking, add hallbooking
def displayhallbooking(request):
     return render(request,'admin/display-hallbooking.html')

def addhallbookingpageview(request):
    cur.execute("select * from tbl_customer")
    cdata= cur.fetchall()
    cur.execute("select * from tbl_hall")
    hdata= cur.fetchall()
    cur.execute("select * from tbl_event")
    edata= cur.fetchall()
    return render(request,'admin/add-hallbooking.html',{'cdata':cdata,'hdata':hdata,'edata':edata})

#display invoice, add invoice
def displayinvoice(request):
     return render(request,'admin/display-invoice.html')

def addinvoicepageview(request):
    cur.execute("select * from tbl_customer")
    cdata= cur.fetchall()
    cur.execute("select * from tbl_order")
    odata= cur.fetchall()
    return render(request,'admin/add-invoice.html',{'odata':odata,'cdata':cdata})

#display menu, add menu
def displaymenu(request):
     return render(request,'admin/display-menu.html')

def addmenupageview(request):
    return render(request,'admin/add-menu.html')

#display order_item, add order_item
def displayorder_item(request):
     return render(request,'admin/display-order_item.html')

def addorder_itempageview(request):
     cur.execute("select * from tbl_order")
     odata= cur.fetchall()
     cur.execute("select * from tbl_product")
     pdata= cur.fetchall()
     return render(request,'admin/add-order_item.html',{'odata':odata,'pdata':pdata})
 
#display orders, add orders
def displayorders(request):
     return render(request,'admin/display-orders.html')

def addorderspageview(request):
    cur.execute("select * from tbl_customer")
    cdata= cur.fetchall()
    cur.execute("select * from tbl_staff")
    sdata= cur.fetchall()
    return render(request,'admin/add-orders.html',{'cdata':cdata,'sdata':sdata})

#display package, add package
def displaypackage(request):
     return render(request,'admin/display-package.html')

def addpackagepageview(request):
    cur.execute("select * from tbl_custpackage")
    cpdata= cur.fetchall()
    return render(request,'admin/add-package.html',{'cpdata':cpdata})

#display Payment, add Payment
def displayPayment(request):
     return render(request,'admin/display-Payment.html')

def addPaymentpageview(request):
    cur.execute("select * from tbl_order")
    odata= cur.fetchall()
    return render(request,'admin/add-Payment.html',{'odata':odata})

#display staff, add staff
def displaystaff(request):
     return render(request,'admin/display-staff.html')

def addstaffpageview(request):
    return render(request,'admin/add-staff.html')

#display subcategory, add subcategory
def displaysubcategory(request):
     return render(request,'admin/display-subcategory.html')

def addsubcategorypageview(request):
    cur.execute("select * from tbl_categories")
    cdata= cur.fetchall()
    return render(request,'admin/add-subcategory.html',{'cdata':cdata})

#display table, add table
def displaytable(request):
     return render(request,'admin/display-table.html')

def addtablepageview(request):
    return render(request,'admin/add-table.html')

#display tablebooking, add tablebooking
def displaytablebooking(request):
     return render(request,'admin/display-tablebooking.html')

def addtablebookingpageview(request):
    cur.execute("select * from tbl_customer")
    cdata= cur.fetchall()
    cur.execute("select * from  tbl_tabel")
    tdata= cur.fetchall()
    return render(request,'admin/add-tablebooking.html',{'cdata':cdata,'tdata':tdata})

 #insert add-admin
def addadminprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    cur.execute("INSERT INTO tbl_admin(admin_name,admin_email,admin_password,admin_contactno)VALUES('{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addadminpageview)

#insert add-area
def addareaprocess(request):
    txt1=request.POST['txt1']
    cur.execute("INSERT INTO tbl_area(area_name)VALUES('{}')".format(txt1))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addareapageview)

 #insert add-category
def addcategoryprocess(request):
    txt1=request.POST['txt1']
    cur.execute("INSERT INTO tbl_categories(category_name)VALUES('{}')".format(txt1))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addcategorypageview)

#insert add-customer
def addcustomerprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    txt5=request.POST['txt5']
    cur.execute("INSERT INTO tbl_customer(cust_name,cust_email,phone_no,cust_password,cust_address)VALUES('{}','{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4,txt5))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addcustomerpageview)

#insert add-cart
def addcartprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    cur.execute("INSERT INTO tbl_cart(qty,cust_id,product_id)VALUES('{}','{}','{}')".format(txt1,txt2,txt3))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addcartpageview)

#insert add-custpacakage
def addcustpackageprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    txt5=request.POST['txt5']
    txt6=request.POST['txt6']
    txt7=request.POST['txt7']
    cur.execute("INSERT INTO tbl_custpackage(custpack_date,custpack_time,no_of_person,custpack_status,total_price,cust_id,menu_id)VALUES('{}','{}','{}','{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4,txt5,txt6,txt7))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addcustpackagepageview)

#insert add-delivery
def adddeliveryprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    txt5=request.POST['txt5']
    txt6=request.POST['txt6']
    cur.execute("INSERT INTO tbl_delivery(delivery_date,delivery_time,delivery_status,delivery_address,order_id,area_id)VALUES('{}','{}','{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4,txt5,txt6))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(adddeliverypageview)

#insert add-event
def addeventprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    cur.execute("INSERT INTO tbl_event(event_name,event_time,event_date,packge_id)VALUES('{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addeventpageview)

#insert add-feedback
def addfeedbackprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    cur.execute("INSERT INTO tbl_feedback(rating,cust_id)VALUES('{}','{}')".format(txt1,txt2))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addfeedbackpageview)

#insert add-hall
def addhallprocess(request):
    txt1=request.POST['txt1']
    cur.execute("INSERT INTO tbl_hall(capacity)VALUES('{}')".format(txt1))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addhallpageview)

#insert add-hallbooking
def addhallbookingprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    txt5=request.POST['txt5']
    txt6=request.POST['txt6']
    txt7=request.POST['txt7']
    cur.execute("INSERT INTO  tbl_hallbooking(hbooking_date,hbooking_time,num_of_guest,hbooking_status,cust_id,hall_id,event_id)VALUES('{}','{}','{}','{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4,txt5,txt6,txt7))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addhallbookingpageview)

#insert add-invoice
def addinvoiceprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    txt5=request.POST['txt5']
    cur.execute("INSERT INTO tbl_invoice(invoice_date,invoice_time,invoice_amount,cust_id,order_id)VALUES('{}','{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4,txt5))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addinvoicepageview)

#insert add-menu
def addmenuprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    cur.execute("INSERT INTO tbl_menu(menu_name,Description)VALUES('{}','{}')".format(txt1,txt2))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addmenupageview)

#insert add-order_item
def addorder_itemprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    cur.execute("INSERT INTO tbl_order_item(quantity,price,order_id,product_id)VALUES('{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addorder_itempageview)

#insert add-orders
def addordersprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    txt5=request.POST['txt5']
    txt6=request.POST['txt6']
    txt7=request.POST['txt7']
    cur.execute("INSERT INTO tbl_order(order_date,order_time,total_amount,payment_method,order_status,cust_id,staff_id)VALUES('{}','{}','{}','{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4,txt5,txt6,txt7))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addorderspageview)

#insert add-package
def addpackageprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    cur.execute("INSERT INTO tbl_packge(packge_name,discription,packge_price,custpack_id)VALUES('{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addpackagepageview)

#insert add-payment
def addpaymentprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    cur.execute("INSERT INTO  tbl_payment(payment_method,payment_status,payment_amount,order_id)VALUES('{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addPaymentpageview)

#insert add-product
def addproductprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4 = request.FILES['txt4']
    fs = FileSystemStorage()
    myfileupload = fs.save(txt4.name, txt4)
    uploaded_file_url = fs.url(myfileupload)
    print("URL: " + uploaded_file_url)
    txt5=request.POST['txt5']
    cur.execute("INSERT INTO tbl_product(product_name,Description,product_price,image_path,subcategory_id)VALUES('{}','{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4,txt5))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addproductpageview)

#insert add-staff
def addstaffprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    txt5=request.POST['txt5']
    txt6=request.POST['txt6']
    txt7=request.POST['txt7']
    cur.execute("INSERT INTO  tbl_staff(staff_name,job_title,join_date,staff_password,staff_gender,staff_email,staff_phone)VALUES('{}','{}','{}','{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4,txt5,txt6,txt7))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addstaffpageview)

#insert add-subcategory
def addsubcategoryprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    cur.execute("INSERT INTO  tbl_subcategory(subcategory_name,category_id)VALUES('{}','{}')".format(txt1,txt2))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addsubcategorypageview)

#insert add-table
def addtableprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    cur.execute("INSERT INTO  tbl_tabel(capacity,status)VALUES('{}','{}')".format(txt1,txt2))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addtablepageview)

#insert add-tablebooking
def addtablebookingprocess(request):
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    txt5=request.POST['txt5']
    txt6=request.POST['txt6']
    cur.execute("INSERT INTO  tbl_tabelbooking(tbooking_date,tbooking_time,num_of_guest,tbooking_status,cust_id,table_id)VALUES('{}','{}','{}','{}','{}','{}')".format(txt1,txt2,txt3,txt4,txt5,txt6))
    conn.commit()
    messages.success(request,'Record Inserted successfully !')
    return redirect(addtablebookingpageview)

#display database-admin
def displayadmin(request):
    cur.execute("SELECT *FROM  tbl_admin")
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-admin.html',{'mydata':data})

#display database-area
def displayarea(request):
    cur.execute("SELECT *FROM  tbl_area")
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-area.html',{'mydata':data})

#display database-category
def displaycategory(request):
    cur.execute('''SELECT 
    tbl_categories.category_id,
    tbl_categories.category_name,
    tbl_menu.menu_name
    FROM tbl_categories
    INNER JOIN tbl_menu
    ON tbl_categories.category_id = tbl_menu.menu_id''')
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-category.html',{'mydata':data})

#display database-customer
def displaycustomer(request):
    cur.execute("SELECT *FROM  tbl_customer")
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-customer.html',{'mydata':data})

#display database-cart
def displaycart(request):
    cur.execute('''SELECT 
    tbl_cart.cart_id,
    tbl_cart.qty,
    tbl_customer.cust_name,
    tbl_product.product_name
    FROM tbl_cart
    INNER JOIN tbl_customer
    ON tbl_cart.cust_id = tbl_customer.cust_id
    INNER JOIN tbl_product
    ON tbl_cart.product_id = tbl_product.product_id''')
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-cart.html',{'mydata':data})

#display database-custpackage
def displaycustpackage(request):
    cur.execute('''SELECT 
    tbl_custpackage.custpack_id,
    tbl_custpackage.custpack_date,
    tbl_custpackage.custpack_time,
    tbl_custpackage.no_of_person,
    tbl_custpackage.custpack_status,
    tbl_custpackage.total_price,
    tbl_customer.cust_name,
    tbl_menu.menu_name
    FROM tbl_custpackage
    INNER JOIN tbl_customer
    ON tbl_custpackage.cust_id = tbl_customer.cust_id
    INNER JOIN tbl_menu
    ON tbl_custpackage.menu_id = tbl_menu.menu_id''')
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-custpackage.html',{'mydata':data})

#display database-delivery
def displaydelivery(request):
    cur.execute('''SELECT 
    tbl_delivery.delivery_id,
    tbl_delivery.delivery_date,
    tbl_delivery.delivery_time,
    tbl_delivery.delivery_status,
    tbl_delivery.delivery_address,
    tbl_order.order_id,
    tbl_area.area_name
    FROM tbl_delivery
    INNER JOIN tbl_order
    ON tbl_delivery.order_id = tbl_order.order_id
    INNER JOIN tbl_area
    ON tbl_delivery.area_id = tbl_area.area_id''')
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-delivery.html',{'mydata':data})

#display database-event
def displayevent(request):
    cur.execute('''SELECT 
    tbl_event.event_id ,
    tbl_event.event_name,
    tbl_event.event_time,
    tbl_event.event_date,
    tbl_packge.packge_name
    FROM tbl_event
    INNER JOIN tbl_packge
    ON tbl_event.packge_id = tbl_packge.package_id''')
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-event.html',{'mydata':data})

#display database-feedback
def displayfeedback(request):
    cur.execute('''SELECT 
    tbl_feedback.feedback_id ,
    tbl_feedback.rating,
    tbl_customer.cust_name
    FROM tbl_feedback
    INNER JOIN tbl_customer
    ON tbl_feedback.cust_id = tbl_customer.cust_id''')
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-feedback.html',{'mydata':data})

#display database-hall
def displayhall(request):
    cur.execute("SELECT *FROM  tbl_hall")
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-hall.html',{'mydata':data})

#display database-hallbooking
def displayhallbooking(request):
    cur.execute('''SELECT 
    tbl_hallbooking.hbooking_id,
    tbl_hallbooking.hbooking_date,
    tbl_hallbooking.hbooking_time,
    tbl_hallbooking.num_of_guest,
    tbl_hallbooking.hbooking_status,
    tbl_customer.cust_name,
    tbl_hall.hall_id,
    tbl_event.event_name
    FROM tbl_hallbooking
    INNER JOIN tbl_customer
    ON tbl_hallbooking.cust_id = tbl_customer.cust_id
    INNER JOIN tbl_hall
    ON tbl_hallbooking.hall_id = tbl_hall.hall_id
    INNER JOIN tbl_event
    ON tbl_hallbooking.event_id = tbl_event.event_id''')
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-hallbooking.html',{'mydata':data})

#display database-invoice
def displayinvoice(request):
    cur.execute('''SELECT 
    tbl_invoice.invoice_id,
    tbl_invoice.invoice_date,
    tbl_invoice.invoice_time,
    tbl_invoice.invoice_amount,
    tbl_customer.cust_name,
    tbl_order.order_id
    FROM tbl_invoice
    INNER JOIN tbl_customer
    ON tbl_invoice.cust_id = tbl_customer.cust_id
    INNER JOIN tbl_order
    ON tbl_invoice.order_id = tbl_order.order_id''')
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-invoice.html',{'mydata':data})

#display database-menu
def displaymenu(request):
    cur.execute("SELECT *FROM tbl_menu")
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-menu.html',{'mydata':data})

#display database-Order_item
def displayorder_item(request):
    cur.execute('''SELECT 
    tbl_order_item.orderitem_id,
    tbl_order_item.quantity,
    tbl_order_item.price,
    tbl_order.order_id,
    tbl_product.product_name
    FROM tbl_order_item
    INNER JOIN tbl_order
    ON tbl_order_item.order_id = tbl_order.order_id
    INNER JOIN tbl_product
    ON tbl_order_item.product_id = tbl_product.product_id''')
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-order_item.html',{'mydata':data})

#display database-Order
def displayorders(request):
    cur.execute('''SELECT 
    tbl_order.order_id,
    tbl_order.order_date,
    tbl_order.order_time,
    tbl_order.total_amount,
    tbl_order.payment_method,
    tbl_order.order_status,
    tbl_customer.cust_name,
    tbl_staff.staff_name
    FROM tbl_order
    INNER JOIN tbl_customer
    ON tbl_order.cust_id = tbl_customer.cust_id
    INNER JOIN tbl_staff
    ON tbl_order.staff_id = tbl_staff.staff_id''')
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-orders.html',{'mydata':data})

#display database-Package
def displaypackage(request):
    cur.execute("SELECT *FROM tbl_packge")
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-package.html',{'mydata':data})

#display database-Payment
def displayPayment(request):
    cur.execute('''SELECT 
    tbl_payment.payment_id,
    tbl_payment.payment_method,
    tbl_payment.payment_status,
    tbl_payment.payment_amount,
    tbl_order.order_id
    FROM tbl_payment
    INNER JOIN tbl_order
    ON tbl_payment.order_id = tbl_order.order_id''')
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-Payment.html',{'mydata':data})

#display database-product
def displayproduct(request):
    cur.execute('''SELECT 
    tbl_product.product_id,
    tbl_product.product_name,
    tbl_product.Description,
    tbl_product.product_price,
    tbl_product.image_path,
    tbl_subcategory.subcategory_name
    FROM tbl_product
    INNER JOIN tbl_subcategory
    ON tbl_product.subcategory_id = tbl_subcategory.subcategory_id''')
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-product.html',{'mydata':data})

#display database-staff
def displaystaff(request):
    cur.execute("SELECT *FROM tbl_staff")
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-staff.html',{'mydata':data})

#display database-sub-category
def displaysubcategory(request):
    cur.execute('''SELECT 
    tbl_subcategory.subcategory_id,
    tbl_subcategory.subcategory_name,
    tbl_categories.category_name
    FROM tbl_subcategory
    INNER JOIN tbl_categories
    ON tbl_subcategory.category_id = tbl_categories.category_id''')
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-subcategory.html',{'mydata':data})

#display database-table
def displaytable(request):
    cur.execute("SELECT *FROM tbl_tabel")
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-table.html',{'mydata':data})

#display database-tablebooking
def displaytablebooking(request):
    cur.execute('''SELECT 
    tbl_tabelbooking.tbooking_id,
    tbl_tabelbooking.tbooking_date,
    tbl_tabelbooking.tbooking_time,
    tbl_tabelbooking.num_of_guest,
    tbl_tabelbooking.tbooking_status,
    tbl_customer.cust_name,
    tbl_tabel.table_id
    FROM tbl_tabelbooking
    INNER JOIN tbl_customer
    ON tbl_tabelbooking.cust_id = tbl_customer.cust_id
    INNER JOIN tbl_tabel
    ON tbl_tabelbooking.table_id = tbl_tabel.table_id''')
    data=cur.fetchall()
    print(list(data))
    return render(request,'admin/display-tablebooking.html',{'mydata':data})

# delete admin
def deleteadmin(request,id):
    print("Delete is ",id)
    cur.execute("delete from tbl_admin where admin_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displayadmin)
#edit admin
def editadminpageview(request,id):
    cur.execute("select * from tbl_admin where admin_id={}".format(id))
    data= cur.fetchone()
    return render(request,'admin/edit-admin.html',{'mydata':data})
#update admin
def updateadminprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    cur.execute("update tbl_admin set admin_name ='{}',admin_email = '{}',admin_password='{}',admin_contactno = '{}' where admin_id	='{}'".format(txt1,txt2,txt3,txt4,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')
    return redirect(displayadmin)

# delete area
def deletearea(request,id):
    print("Delete is ",id)
    cur.execute("delete from tbl_area where area_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displayarea)
#edit area
def editareapageview(request,id):
    cur.execute("select * from tbl_area where area_id={}".format(id))
    data= cur.fetchone()
    return render(request,'admin/edit-area.html',{'mydata':data})
#update area
def updateareaprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    cur.execute("update tbl_area set area_name ='{}' where area_id	='{}'".format(txt1,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')
    return redirect(displayarea)

# delete category
def deletecategory(request,id):
    print("Delete is ",id)
    cur.execute("delete from tbl_categories where category_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displaycategory)
#edit category
def editcategorypageview(request,id):
    cur.execute("select * from tbl_menu where menu_id={}".format(id))
    mdata= cur.fetchall()
    cur.execute("select * from tbl_categories where category_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-category.html',{'mdata':mdata,'mydata':data})
#update category
def updatecategoryprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    cur.execute("update tbl_categories set category_name = '{}' , menu_id = '{}' where category_id='{}' ".format(txt1,txt2,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')
    return redirect(displaycategory)

# delete customer
def deletecustomer(request,id):
    print("Delete is ",id)
    cur.execute("delete from tbl_customer where cust_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displaycustomer)
#edit customer
def editcustomerpageview(request,id):
    cur.execute("select * from tbl_customer where cust_id={}".format(id))
    data= cur.fetchone()
    return render(request,'admin/edit-customer.html',{'mydata':data})
#update customer
def updatecustomerprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    txt5=request.POST['txt5']
    cur.execute("update tbl_customer set cust_name ='{}',cust_email = '{}',phone_no='{}',cust_password = '{}',cust_address = '{}' where cust_id='{}'".format(txt1,txt2,txt3,txt4,txt5,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')
    return redirect(displaycustomer)

# delete cart
def deletecart(request,id):
    print("Delete is ",id)
    cur.execute("delete from  tbl_cart where cart_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displaycart)
#edit PRODUCT
def editcartpageview(request,id):
    cur.execute("select * from tbl_customer".format(id))
    cdata= cur.fetchall()
    cur.execute("select * from tbl_product".format(id))
    pdata= cur.fetchall()
    cur.execute("select * from tbl_cart where cart_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-product.html',{'cdata':cdata,'pdata':pdata,'mydata':data})
#update product
def updatecartprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    cur.execute("update tbl_cart set qty='{}',cust_id='{}',product_id='{}' where cart_id='{}'".format(txt1,txt2,txt3,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')
    return redirect(displaycart)

# delete cust_package
def deletecustpackage(request,id):
    print("Delete is ",id)
    cur.execute("delete from tbl_custpackage where custpack_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displaycustpackage)
#edit cust-package
def editcustpackagepageview(request,id):
    cur.execute("select * from tbl_customer where cust_id={}".format(id))
    cdata= cur.fetchall()
    cur.execute("select * from tbl_menu where menu_id={}".format(id))
    mdata= cur.fetchall()
    cur.execute("select * from tbl_custpackage where custpack_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-custpackage.html',{'cdata':cdata,'mdata':mdata,'mydata':data})
#update cust-package
def updatecustpackageprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    txt5=request.POST['txt5']
    txt6=request.POST['txt6']
    txt7=request.POST['txt7']
    cur.execute("update tbl_custpackage set custpack_date='{}',custpack_time='{}',no_of_person='{}',custpack_status='{}',total_price='{}',cust_id='{}',menu_id='{}' where custpack_id='{}'".format(txt1,txt2,txt3,txt4,txt5,txt6,txt7,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')
    return redirect(displaycustpackage)

# delete delivery
def deletedelivery(request,id):
    print("Delete is ",id)
    cur.execute("delete from tbl_delivery where delivery_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displaydelivery)
#edit delivery
def editdeliverypageview(request,id):
    id=id
    cur.execute("select * from tbl_order where order_id={}".format(id))
    odata= cur.fetchall()
    cur.execute("select * from tbl_area where area_id={}".format(id))
    adata= cur.fetchall()
    cur.execute("select * from tbl_delivery where delivery_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-delivery.html',{'odata':odata,'adata':adata,'mydata':data})
#update delivery
def updatedeliveryprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    txt5=request.POST['txt5']
    txt6=request.POST['txt6']
    cur.execute("update tbl_delivery set delivery_date='{}',delivery_time='{}',delivery_status='{}',delivery_address='{}',order_id='{}',area_id='{}' where delivery_id='{}'".format(txt1,txt2,txt3,txt4,txt5,txt6,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')
    return redirect(displaydelivery)

# delete event
def deleteevent(request,id):
    print("Delete is ",id)
    cur.execute("delete from tbl_event where event_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displayevent)
#edit event
def editeventpageview(request,id):
    cur.execute("select * from tbl_packge where package_id={}".format(id))
    pdata= cur.fetchall()
    cur.execute("select * from tbl_event where event_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-event.html',{'pdata':pdata,'mydata':data})
#update -event
def updateeventprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    cur.execute("update tbl_event set event_name='{}',event_time='{}',event_date='{}',packge_id='{}' where event_id='{}'".format(txt1,txt2,txt3,txt4,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')
    return redirect(displayevent)

# delete feedback
def deletefeedback(request,id):
    print("Delete is ",id)
    cur.execute("delete from tbl_feedback where feedback_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displayfeedback)
#edit feedback
def editfeedbackpageview(request,id):
    cur.execute("select * from tbl_customer where cust_id={}".format(id))
    cdata= cur.fetchall()
    cur.execute("select * from tbl_feedback where feedback_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-feedback.html',{'cdata':cdata,'mydata':data})
#update feedback
def updatefeedbackprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    cur.execute("update tbl_feedback set rating='{}',cust_id='{}' where feedback_id='{}'".format(txt1,txt2,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')       
    return redirect(displayfeedback)

# delete hall
def deletehall(request,id):
    print("Delete is ",id)
    cur.execute("delete from tbl_hall where hall_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displayhall)
#edit hall
def edithallpageview(request,id):
    cur.execute("select * from tbl_hall where hall_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-hall.html',{'mydata':data})
#update hall
def updatehallprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    cur.execute("update tbl_hall set capacity='{}' where hall_id='{}'".format(txt1,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')       
    return redirect(displayhall)

# delete hallbooking
def deletehallbooking(request,id):
    print("Delete is ",id)
    cur.execute("delete from tbl_hallbooking where hbooking_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displayhallbooking)
#edit hallbooking
def edithallbookingpageview(request,id):
    cur.execute("select * from tbl_customer where cust_id={}".format(id))
    cdata= cur.fetchall()
    cur.execute("select * from tbl_hall where hall_id={}".format(id))
    hdata= cur.fetchall()
    cur.execute("select * from tbl_event where event_id={}".format(id))
    edata= cur.fetchall()
    cur.execute("select * from tbl_hallbooking where hbooking_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-hallbooking.html',{'cdata':cdata,'hdata':hdata,'edata':edata,'mydata':data})
#update hallbooking
def updatehallbookingprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    txt5=request.POST['txt5']
    txt6=request.POST['txt6']
    txt7=request.POST['txt7']
    cur.execute("update tbl_hallbooking set hbooking_date='{}',hbooking_time='{}',num_of_guest='{}',hbooking_status='{}',cust_id='{}',hall_id='{}',event_id='{}' where hbooking_id='{}'".format(txt1,txt2,txt3,txt4,txt5,txt6,txt7,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')  
    return redirect(displayhallbooking)

# delete invoice
def deleteinvoice(request,id):
    print("Delete is ",id)
    cur.execute("delete from tbl_invoice where invoice_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displayinvoice)
#edit invoice
def editinvoicepageview(request,id):
    cur.execute("select * from tbl_customer where cust_id={}".format(id))
    cdata= cur.fetchall()
    cur.execute("select * from tbl_order where order_id={}".format(id))
    odata= cur.fetchall()
    cur.execute("select * from tbl_invoice where invoice_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-invoice.html',{'cdata':cdata,'odata':odata,'mydata':data})
#update invoice
def updateinvoiceprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    txt5=request.POST['txt5']
    cur.execute("update tbl_invoice set invoice_date='{}',invoice_time='{}',invoice_amount='{}',cust_id='{}',order_id='{}' where invoice_id='{}'".format(txt1,txt2,txt3,txt4,txt5,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !') 
    return redirect(displayinvoice)

# delete menu
def deletemenu(request,id):
    print("Delete is ",id)
    cur.execute("delete from  tbl_menu where menu_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displaymenu)
#edit menu
def editmenupageview(request,id):
    cur.execute("select * from tbl_menu where menu_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-menu.html',{'mydata':data})
#update menu
def updatemenuprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    cur.execute("update tbl_menu set menu_name='{}',menu_price='{}',menu_image='{}' where menu_id='{}'".format(txt1,txt2,txt3,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !') 
    return redirect(displaymenu)

# delete order
def deleteorders(request,id):
    print("Delete is ",id)
    cur.execute("delete from  tbl_order where order_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displayorders)
#edit order
def editorderpageview(request,id):
    cur.execute("select * from tbl_customer where cust_id={}".format(id))
    cdata= cur.fetchall()
    cur.execute("select * from tbl_staff where staff_id={}".format(id))
    sdata= cur.fetchall()
    cur.execute("select * from tbl_order where order_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-orders.html',{'cdata':cdata,'sdata':sdata,'mydata':data})
#update order
def updateorderprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    txt5=request.POST['txt5']
    txt6=request.POST['txt6']
    txt7=request.POST['txt7']
    cur.execute("update tbl_order set order_date='{}',order_time='{}',total_amount='{}',payment_method='{}',order_status='{}',cust_id='{}',staff_id='{}' where order_id='{}'".format(txt1,txt2,txt3,txt4,txt5,txt6,txt7,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')
    return redirect(displayorders)

# delete order_item
def deleteorder_item(request,id):
    print("Delete is ",id)
    cur.execute("delete from tbl_order_item where orderitem_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displayorder_item)
#edit order_item
def editorder_itempageview(request,id):
    cur.execute("select * from tbl_order where order_id={}".format(id))
    odata= cur.fetchall()
    cur.execute("select * from tbl_product where product_id={}".format(id))
    pdata= cur.fetchall()
    cur.execute("select * from tbl_order_item where orderitem_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-order_item.html',{'odata':odata,'pdata':pdata,'mydata':data})
#update order_item
def updateorder_itemprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    cur.execute("update tbl_order_item set quantity='{}',price='{}',order_id='{}',product_id='{}' where orderitem_id='{}'".format(txt1,txt2,txt3,txt4,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')
    return redirect(displayorder_item)


# delete package
def deletepackage(request,id):
    print("Delete is ",id)
    cur.execute("delete from tbl_packge where package_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displaypackage)
#edit package
def editpackagepageview(request,id):
    cur.execute("select * from tbl_custpackage where custpack_id={}".format(id))
    cpdata= cur.fetchall()
    cur.execute("select * from tbl_packge where package_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-package.html',{'cpdata':cpdata,'mydata':data})
#update package
def updatepackageprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    cur.execute("update tbl_packge set packge_name='{}',discription='{}',packge_price='{}',custpack_id='{}' where package_id='{}'".format(txt1,txt2,txt3,txt4,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !') 
    return redirect(displaypackage)

# delete payment
def deletePayment(request,id):
    print("Delete is ",id)
    cur.execute("delete from tbl_payment where payment_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displayPayment)
#edit payment
def editpaymentpageview(request,id):
    cur.execute("select * from tbl_order where order_id={}".format(id))
    odata= cur.fetchall()
    cur.execute("select * from tbl_payment where payment_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-payment.html',{'odata':odata,'mydata':data})
#update -payment
def updatepaymentprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    cur.execute("update tbl_payment set payment_method='{}',payment_status='{}',payment_amount='{}',order_id='{}' where payment_id='{}'".format(txt1,txt2,txt3,txt4,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')
    return redirect(displayPayment)

# delete product
def deleteproduct(request,id):
    print("Delete is ",id)
    cur.execute("delete from  tbl_product where product_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displayproduct)
#edit PRODUCT
def editproductpageview(request,id):
    cur.execute("select * from tbl_subcategory".format(id))
    scdata= cur.fetchall()
    cur.execute("select * from tbl_product where product_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-product.html',{'scdata':scdata,'mydata':data})
#update product
def updateproductprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    txt5=request.POST['txt5']
    cur.execute("update tbl_product set product_name='{}',Description='{}',product_price='{}',image_path='{}',subcategory_id='{}' where product_id='{}'".format(txt1,txt2,txt3,txt4,txt5,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')
    return redirect(displayproduct)

# delete staff
def deletestaff(request,id):
    print("Delete is ",id)
    cur.execute("delete from  tbl_staff where staff_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displaystaff)
#edit staff
def editstaffpageview(request,id):
    cur.execute("select * from tbl_staff where staff_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-staff.html',{'mydata':data})
#update staff
def updatestaffprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    txt5=request.POST['txt5']
    txt6=request.POST['txt6']
    txt7=request.POST['txt7']
    cur.execute("update tbl_staff set staff_name='{}',job_title='{}',join_date='{}',staff_password='{}',staff_gender='{}',staff_email='{}',staff_phone='{}' where staff_id='{}'".format(txt1,txt2,txt3,txt4,txt5,txt6,txt7,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')
    return redirect(displaystaff)

# delete subcategory
def deletesubcategory(request,id):
    print("Delete is ",id)
    cur.execute("delete from  tbl_subcategory where subcategory_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displaysubcategory)
#edit subcategory
def editsubcategorypageview(request,id):
    cur.execute("select * from tbl_categories ".format(id))
    cdata=cur.fetchall()
    cur.execute("select * from tbl_subcategory where subcategory_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-subcategory.html',{'cdata':cdata,'mydata':data})
#udate subcategory
def updatesubcategoryprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    cur.execute("update tbl_subcategory set subcategory_name='{}',category_id='{}' where subcategory_id='{}'".format(txt1,txt2,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')
    return redirect(displaysubcategory)

# delete table
def deletetable(request,id):
    print("Delete is ",id)
    cur.execute("delete from  tbl_tabel where table_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displaytable)
#edit table
def edittablepageview(request,id):
    cur.execute("select * from tbl_tabel where table_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-table.html',{'mydata':data})
#update table
def updatetableprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    cur.execute("update tbl_tabel set capacity='{}',status='{}' where table_id='{}'".format(txt1,txt2,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')
    return redirect(displaytable)

# delete tablebooking
def deletetablebooking(request,id):
    print("Delete is ",id)
    cur.execute("delete from tbl_tabelbooking where tbooking_id={}".format(id))
    conn.commit()
    messages.success(request,'Record Deleted successfully !')
    return redirect(displaytablebooking)
#edit tablebooking
def edittablebookingpageview(request,id):
    cur.execute("select * from tbl_customer where cust_id={}".format(id))
    cdata=cur.fetchall()
    cur.execute("select * from tbl_tabel where table_id={}".format(id))
    tdata=cur.fetchall()
    cur.execute("select * from tbl_tabelbooking where tbooking_id={}".format(id))
    data=cur.fetchone()
    return render(request,'admin/edit-tablebooking.html',{'cdata':cdata,'tdata':tdata,'mydata':data})
#update tablebooking
def updatetablebookingprocess(request,id):
    id=id
    txt1=request.POST['txt1']
    txt2=request.POST['txt2']
    txt3=request.POST['txt3']
    txt4=request.POST['txt4']
    txt5=request.POST['txt5']
    txt6=request.POST['txt6']
    cur.execute("update tbl_tabelbooking set tbooking_date='{}',tbooking_time='{}',num_of_guest='{}',tbooking_status='{}',cust_id='{}',table_id='{}' where tbooking_id='{}'".format(txt1,txt2,txt3,txt4,txt5,txt6,id))
    conn.commit()
    messages.success(request,'Record Updated successfully !')
    return redirect(displaytablebooking)
    
# admin-login
def adminloginpageview(request):
    return render(request,'admin/admin-login.html')

def loginpageprocess(request):
    uemail=request.POST['txt1']
    upassword=request.POST['txt2']
    cur.execute("select * from `tbl_admin` where `admin_email`='{}' and `admin_password`='{}'".format(uemail,upassword))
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
            return render(request,'admin/admin-login.html')
    messages.success(request,'Login Failed!')
    return render(request,'admin/admin-login.html')

#user-home
def userhome(request):
    if 'user_email' in request.COOKIES and request.session.has_key('user_email'):
        admin_emails=request.session['user_email']
        admin_emailc=request.COOKIES['user_email']
        print("session Email is "+ admin_emails)
        print("Cookie Email is "+ admin_emailc)
        return render(request,'admin/userhome.html')
    else:
        return redirect(loginpageview)  

#def adminloginpage(request):
   # return redirect(adminloginpageview)

# admin-forgotpassword
def forgatepasswordpageview(request):
    return render(request,'admin/forgotpassword.html')


    #logout
def userlogout(request):
    del request.session['user_email']
    del request.session['user_id']
    response = redirect(loginpageview)
    response.delete_cookie('user_id')
    response.delete_cookie('user_email')
    return response

 #session   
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

#change-password
def changepassword(request):
    return render(request,'admin/changepassword.html')

def changepasswordprocess(request):
    if 'user_id' in request.COOKIES and request.session.has_key('user_id'):
        user_id = request.session['user_id']
        opass = request.POST['opass']
        npass = request.POST['npass']
        cpass = request.POST['cpass']
        cur.execute("select * from tbl_admin where admin_id={}".format(user_id))
        db_data = cur.fetchone()
        if db_data is not None:
            if len(db_data) > 0:
                oldpassword_db = db_data[3]
                print(oldpassword_db)
                print(opass)
                if opass == oldpassword_db:
                    if npass != cpass:
                        messages.success(request,'New and confirm Password not Matched')
                        return render(request,'admin/changepassword.html')
                    else:
                        cur.execute("update tbl_admin set admin_password = {} where admin_id = {}".format(npass,user_id))
                        conn.commit()
                        messages.success(request,'Password change sucessfully')
                        return render(request,'admin/changepassword.html')
                else:
                    messages.success(request,'Old Password not matched')
                    return render(request,'admin/changepassword.html')
            else:
                redirect(loginpageview)
        else:
            redirect(loginpageview)
    else:
        redirect(loginpageview)
        

#forgot password
def adminforgotpageview(request):
    return render(request,'admin/admin-forgot.html')

def forgotpageprocess(request):
    uemail=request.POST['txt1']
    print("aayu")
    cur.execute("select * from `tbl_admin` where `admin_email`='{}'".format(uemail))
    data=cur.fetchone()
    if data is not None:
        if len(data) > 0:
            user_db_password=data[3]
            subject='Forgot Password'
            message="Hi Password is " +user_db_password + " Do Login"
            email_from=settings.EMAIL_HOST_USER
            recipient_list=[uemail]
            send_mail(subject,message,email_from,recipient_list)
            messages.success(request,'Password sent on Mail ID')
        else:
            messages.success(request,'Wrong Email Details')
            return render(request,'admin/admin-login.html')
    return render(request,'admin/admin-forgot.html')


#report

def reportproduct(request):
    cur.execute("SELECT * FROM tbl_subcategory")
    data = cur.fetchall()
    #return list(data)
    print(list(data))
    return render(request,'admin/report/productreport.html',{'mydata':data})

def reportproduct1(request):
    if request.method == 'POST':
        print(request.POST)
        id = request.POST['txt1']
        cur.execute("SELECT * FROM tbl_subcategory")
        data = cur.fetchall()
        cur.execute('''SELECT tbl_product.product_id
    , tbl_product.product_name
    , tbl_product.Description
    , tbl_product.product_price
    , tbl_subcategory.subcategory_name
    , tbl_product.image_path
FROM
    tbl_subcategory
    INNER JOIN tbl_product 
        ON (tbl_subcategory.subcategory_id = tbl_product.subcategory_id) WHERE tbl_subcategory.subcategory_id = '{}' '''.format(id))

        data1 = cur.fetchall()
        return render(request,'admin/report/productreport.html',{'mydata':data,'mydata1':data1})
    else:
        return redirect(reportproduct)

def reportproductb1(request):
    return render(request,'admin/report/productreport2.html')

def reportproductb2(request):
    if request.method == 'POST':
        txt1 = request.POST['q']
        cur.execute('''SELECT
    tbl_product.product_id
    , tbl_product.product_name
    , tbl_product.Description
    , tbl_product.product_price
    , tbl_subcategory.subcategory_name
    , tbl_product.image_path
     
FROM
    tbl_subcategory
    INNER JOIN tbl_product 
        ON (tbl_subcategory.subcategory_id = tbl_product.subcategory_id)
      WHERE tbl_product.product_name like '%{}%' '''.format(txt1))

        data1 = cur.fetchall()
        return render(request,'admin/report/productreport2.html',{'mydata1':data1})
    else:
        return redirect(reportproductb1)
    
def reportorder(request):
    cur.execute("SELECT * FROM tbl_order")
    data = cur.fetchall()
    #return list(data)
    print(list(data))
    return render(request,'admin/report/orderreport.html',{'mydata':data})

def reportorder2(request):
    if request.method == 'POST':
        print(request.POST)
        sd = request.POST['txt1']
        ed = request.POST['txt2']
        date_object1 = datetime.strptime(sd,"%Y-%m-%d")
        date_object2 = datetime.strptime(ed,"%Y-%m-%d")
        formatted_date1 = date_object1.strftime("%d-%m-%Y")
        formatted_date2 = date_object2.strftime("%d-%m-%Y")
        print(sd)
        print(date_object1)
        print(formatted_date1)
        cur.execute("SELECT * FROM tbl_order")
        data = cur.fetchall()
        cur.execute('''SELECT
    tbl_order.order_id 
    , tbl_order.order_date
    , tbl_order.order_status
    , tbl_customer.cust_name
    , tbl_customer.cust_id

FROM
    tbl_customer
    INNER JOIN tbl_order 
        ON (tbl_customer.cust_id = tbl_order.cust_id) 
        WHERE order_date between '{}' and '{}' '''.format(formatted_date1,formatted_date2))

        data1 = cur.fetchall()
        return render(request,'admin/report/orderreport.html',{'mydata':data,'mydata1':data1})
    else:
        return redirect(reportorder)
    
def reportorder3(request):
    cur.execute("SELECT * FROM tbl_customer")
    data = cur.fetchall()
    #return list(data)
    print(list(data))
    return render(request,'admin/report/orderreport2.html',{'mydata':data})

def reportorder4(request):
    if request.method == 'POST':
        print(request.POST)
        uname = request.POST['txt1']
        cur.execute("SELECT * FROM tbl_customer")
        data = cur.fetchall()
        cur.execute('''SELECT
    tbl_order.order_id
    , tbl_order.order_date
    , tbl_order.order_status
    , tbl_customer.cust_name
    , tbl_order.payment_method
     
FROM
    tbl_customer
    INNER JOIN tbl_order 
        ON (tbl_customer.cust_id  = tbl_order.cust_id ) WHERE tbl_customer.cust_id  =  '{}' '''.format(uname))

        data1 = cur.fetchall()
        return render(request,'admin/report/orderreport2.html',{'mydata':data,'mydata1':data1})
    else:
        return redirect(reportorder)
