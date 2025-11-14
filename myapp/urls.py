from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',views.myhome,name='myhome'),
    path('mydashboard',views.mydashboardpageview,name='mydashboard'),
    path('form',views.formpageview,name='form'),
    path('process',views.formpageview,name='process'),
    path('admin',views.adminpageview,name='admin'),
    path('area',views.areapageview,name='area'),
    path('customer',views.customerpageview,name='customer'),
    path('cart',views.cartpageview,name='cart'),
    path('menu',views.menupageview,name='menu'),
    path('category',views.categorypageview,name='category'),
    path('category1',views.categorypagecategory1),
    path('subcategory',views.subcategorypageview,name='subcategory'),
    path('product',views.productpageview,name='product'),
    path('orders',views.orderspageview,name='orders'),
    path('orders_item',views.orders_itempageview,name='orders_item'),
    path('table',views.tablepageview,name='table'),
    path('tablebooking',views.tablebookingpageview,name='tablebooking'),
    path('tbooking1',views.tablebookingpagetbooking1),
    path('hall',views.hallpageview,name='hall'),
    path('hallbooking',views.hallbookingpageview,name='hallbooking'),
    path('delivery',views.deliverypageview,name='delivery'),
    path('custpackage',views.custpackagepageview,name='custpackage'),
    path('package',views.packagepageview,name='package'),
    path('events',views.eventspageview,name='events'),
    path('invoice',views.invoicepageview,name='invoice'),
    path('payment',views.paymentpageview,name='payment'),
    path('feedback',views.feedbackpageview,name='feedback'),
    path('staff',views.staffpageview,name='staff'),
    path('login',views.loginpageview,name='login'),
    path('signup',views.signuppageview,name='signup'),
    path('form5',views.form5pageview),
    path('procces',views.form5pageprocces),
    path('display',views.displaydata),
    path('delete/<int:id>',views.deletedata),
    path('edit/<int:id>',views.editdata),

    #add-admin,display-admin
    path('add-admin',views.addadminpageview,name='add-admin'),
    path('view-admin',views.displayadmin),

    #add-area,display-area
    path('add-area',views.addareapageview,name='add-area'),
    path('view-area',views.displayarea),

    #add-product,display-product
    path('add-product',views.addproductpageview,name='add-product'),
    path('view-product',views.displayproduct),

    #add-category,display category
    path('add-category',views.addcategorypageview,name='add-category'), 
    path('view-category',views.displaycategory),
    
    #display customer, add customer
    path('view-customer',views.displaycustomer),
    path('add-customer',views.addcustomerpageview,name='add-customer'),

    #display cart
    path('view-cart',views.displaycart),
    path('add-cart',views.addcartpageview,name='add-cart'),

    #display custpackage, add custpackage
   path('view-custpackage',views.displaycustpackage),
   path('add-custpackage',views.addcustpackagepageview,name='add-custpacakage'),

   #display delivery, add delivery
   path('view-delivery',views.displaydelivery),
   path('add-delivery',views.adddeliverypageview,name='add-delivery'),

   #display event, add event
   path('view-event',views.displayevent),
   path('add-event',views.addeventpageview,name='add-event'),

   #display feedback, add feedback
   path('view-feedback',views.displayfeedback),
   path('add-feedback',views.addfeedbackpageview,name='add-feedback'),

   #display hall, add hall
   path('view-hall',views.displayhall),
   path('add-hall',views.addhallpageview,name='add-hall'),

   #display hallbooking, add hall
   path('view-hallbooking',views.displayhallbooking),
   path('add-hallbooking',views.addhallbookingpageview,name='add-hallbooking'),

   #display invoice, add hall
   path('view-invoice',views.displayinvoice),
   path('add-invoice',views.addinvoicepageview,name='add-invoice'),

   #display menu, add menu
   path('view-menu',views.displaymenu),
   path('add-menu',views.addmenupageview,name='add-menu'),

   #display order_item, add order_item
   path('view-order_item',views.displayorder_item),
   path('add-order_item',views.addorder_itempageview,name='add-order_item'),

   #display orders, add orders
   path('view-orders',views.displayorders),
   path('add-orders',views.addorderspageview,name='add-orders'),

   #display package, add package
   path('view-package',views.displaypackage),
   path('add-package',views.addpackagepageview,name='add-package'),

    #display payment, add payment
   path('view-payment',views.displayPayment),
   path('add-payment',views.addPaymentpageview,name='add-payment'),

   #display staff, add staff
   path('view-staff',views.displaystaff),
   path('add-staff',views.addstaffpageview,name='add-staff'),

   #display subcategory, add subcategory
   path('view-subcategory',views.displaysubcategory),
   path('add-subcategory',views.addsubcategorypageview,name='add-subcategory'),

   #display table, add table
   path('view-table',views.displaytable),
   path('add-table',views.addtablepageview,name='add-table'),

   #display tablebooking, add tablebooking
   path('view-tablebooking',views.displaytablebooking),
   path('add-tablebooking',views.addtablebookingpageview,name='add-tablebooking'),

    path('updateprocces',views.updatedata),

    #insert add-admin
    path('add-admin-process',views.addadminprocess),

     #insert add-area
    path('add-area-process',views.addareaprocess),

    #insert add-category
    path('add-category-process',views.addcategoryprocess),

    #insert add-customer
    path('add-customer-process',views.addcustomerprocess),

    #insert add-cart
    path('add-cart-process',views.addcartprocess),

    #insert add-custpackage
    path('add-custpackage-process',views.addcustpackageprocess),

    #insert add-delivery
    path('add-delivery-process',views.adddeliveryprocess),

    #insert add-event
    path('add-event-process',views.addeventprocess),

    #insert add-feedback
    path('add-feedback-process',views.addfeedbackprocess),

    #insert add-hall
    path('add-hall-process',views.addhallprocess),

    #insert add-hallbooking
    path('add-hallbooking-process',views.addhallbookingprocess),

    #insert add-invoice
    path('add-invoice-process',views.addinvoiceprocess),

    #insert add-menu
    path('add-menu-process',views.addmenuprocess),

    #insert add-order_item
    path('add-order_item-process',views.addorder_itemprocess),

     #insert add-orders
    path('add-orders-process',views.addordersprocess),

    #insert add-package
    path('add-package-process',views.addpackageprocess),

    #insert add-payment
    path('add-payment-process',views.addpaymentprocess),

    #insert add-product
    path('add-product-process',views.addproductprocess),

    #insert add-staff
    path('add-staff-process',views.addstaffprocess),

    #insert add-subcategory
    path('add-subcategory-process',views.addsubcategoryprocess),

    #insert add-table
    path('add-table-process',views.addtableprocess),

    #insert add-tablebooking
    path('add-tablebooking-process',views.addtablebookingprocess),

    #delete admin
    path('admindelete/<int:id>',views.deleteadmin),
    #edit admin
    path('adminedit/<int:id>',views.editadminpageview),
    #update admin
    path('update-admin-process/<int:id>',views.updateadminprocess),

    #delete area
    path('areadelete/<int:id>',views.deletearea),
    #edit area
    path('areaedit/<int:id>',views.editareapageview),
    #update area
    path('update-area-process/<int:id>',views.updateareaprocess),


    #delete category
    path('categorydelete/<int:id>',views.deletecategory),
    #edit category
    path('categoryedit/<int:id>',views.editcategorypageview),
    #update category
    path('update-category-process/<int:id>',views.updatecategoryprocess),

    #delete customer
    path('customerdelete/<int:id>',views.deletecustomer),
    #edit customer
    path('customeredit/<int:id>',views.editcustomerpageview),
    #update customer
    path('update-customer-process/<int:id>',views.updatecustomerprocess),

    #delete custpackage
    path('custpackagedelete/<int:id>',views.deletecustpackage),
    #edit custpackage
    path('custpackageedit/<int:id>',views.editcustpackagepageview),
    #update custpackage
    path('update-custpackage-process/<int:id>',views.updatecustpackageprocess),

    #delete delivery
    path('deliverydelete/<int:id>',views.deletedelivery),
     #edit delivery
    path('deliveryedit/<int:id>',views.editdeliverypageview),
    #update delivery
    path('update-delivery-process/<int:id>',views.updatedeliveryprocess),


    #delete EVENT
    path('eventdelete/<int:id>',views.deleteevent),
     #edit event
    path('eventedit/<int:id>',views.editeventpageview),
    #update event
    path('update-event-process/<int:id>',views.updateeventprocess),

    #delete feedback
    path('feedbackdelete/<int:id>',views.deletefeedback),
     #edit feedback
    path('feedbackedit/<int:id>',views.editfeedbackpageview),
    #update feedback
    path('update-feedback-process/<int:id>',views.updatefeedbackprocess),

    #delete hall
    path('halldelete/<int:id>',views.deletehall),
     #edit hall
    path('halledit/<int:id>',views.edithallpageview),
    #update hall
    path('update-hall-process/<int:id>',views.updatehallprocess),

    #delete hallbooking
    path('hallbookingdelete/<int:id>',views.deletehallbooking),
     #edit hallbooking
    path('hallbookingedit/<int:id>',views.edithallbookingpageview),
    #update hallbooking
    path('update-hallbooking-process/<int:id>',views.updatehallbookingprocess),

    #delete invoice
    path('invoicedelete/<int:id>',views.deleteinvoice),
     #edit hallbooking
    path('invoiceedit/<int:id>',views.editinvoicepageview),
    #update hallbooking
    path('update-invoice-process/<int:id>',views.updateinvoiceprocess),

    #delete menu
    path('menudelete/<int:id>',views.deletemenu),
    #edit menu
    path('menuedit/<int:id>',views.editmenupageview),
    #update menu
    path('update-menu-process/<int:id>',views.updatemenuprocess),


    #delete ORDERS
    path('ordersdelete/<int:id>',views.deleteorders),
    #edit ORDERS
    path('ordersedit/<int:id>',views.editorderpageview),
    #update ORDERS
    path('update-orders-process/<int:id>',views.updateorderprocess),

    #delete ORDERS_item
    path('order_itemdelete/<int:id>',views.deleteorder_item),
    #edit ORDERS_item
    path('order_itemedit/<int:id>',views.editorder_itempageview),
    #update ORDERS_item
    path('update-order_item-process/<int:id>',views.updateorder_itemprocess),

    #delete package
    path('packagedelete/<int:id>',views.deletepackage),
    #edit package
    path('packageedit/<int:id>',views.editpackagepageview),
    #update package
    path('update-package-process/<int:id>',views.updatepackageprocess),

    #delete payment
    path('paymentdelete/<int:id>',views.deletePayment),
    #edit payment
    path('paymentedit/<int:id>',views.editpaymentpageview),
    #update payment
    path('update-payment-process/<int:id>',views.updatepaymentprocess),

    #delete product
    path('productdelete/<int:id>',views.deleteproduct),
    #edit product
    path('productedit/<int:id>',views.editproductpageview),
    #update product
    path('update-product-process/<int:id>',views.updateproductprocess),

    #delete staff
    path('staffdelete/<int:id>',views.deletestaff),
    #edit staff
    path('staffedit/<int:id>',views.editstaffpageview),
    #update staff
    path('update-staff-process/<int:id>',views.updatestaffprocess),

    #delete subcategory
    path('subcategorydelete/<int:id>',views.deletesubcategory),
    #edit subcategory
    path('subcategoryedit/<int:id>',views.editsubcategorypageview),
    #update subcategory
    path('update-subcategory-process/<int:id>',views.updatesubcategoryprocess),

    #delete table
    path('tabledelete/<int:id>',views.deletetable),
    #edit subcategory
    path('tableedit/<int:id>',views.edittablepageview),
    #update subcategory
    path('update-table-process/<int:id>',views.updatetableprocess),

    #delete tablebooking
    path('tablebookingdelete/<int:id>',views.deletetablebooking),
    #edit tablebooking
    path('tablebookingedit/<int:id>',views.edittablebookingpageview),
    #update tablebooking
    path('update-tablebooking-process/<int:id>',views.updatetablebookingprocess),

    #delete cart
    path('cartdelete/<int:id>',views.deletecart),
    #edit cart
    path('cartedit/<int:id>',views.editcartpageview),
    #update cart
    path('update-cart-process/<int:id>',views.updatecartprocess),

   
    #admin-login
    path('adminlogin',views.adminloginpageview),
    path('loginprocess',views.loginpageprocess),
    #path('',views.adminloginpage)

    path('userhome',views.userhome),
    path('userlogout',views.userlogout),

    #change-password
    path('changepassword',views.changepassword),
    path('changepasswordprocess',views.changepasswordprocess),

    
    path('forgotpassword',views.adminforgotpageview),
    path('forgotpageprocess',views.forgotpageprocess),

    path('reportproduct',views.reportproduct,name='reportproduct'),
    path('reportproduct1',views.reportproduct1,name='reportproduct1'),
    path('reportproduct2',views.reportproduct1,name='reportproduct1'),
    
    path('reportproductb1',views.reportproductb1,name='reportproductb1'),
    path('reportproductb2',views.reportproductb2,name='reportproductb2'),
    
    path('reportorder',views.reportorder,name='reportorder'),
    path('reportorder2',views.reportorder2,name='reportorder2'),
    path('reportorder3',views.reportorder3,name='reportorder3'),
    path('reportorder4',views.reportorder4,name='reportorder4'),
    
]+ static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)