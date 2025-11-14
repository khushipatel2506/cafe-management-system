from django.urls import path
from . import views

urlpatterns = [
    path('signup',views.signuppageview,name='signup'),
    path('signupprocess',views.signuppageprocess),
    path('login',views.loginpageview,name='login'),
    path('forgotpassword',views.forgotpasswordpageview,name='forgotpassword'),
    path('home',views.homepageview,name='home'),
    path('about',views.aboutpageview,name='about'),
    path('contact-us',views.contactuspageview,name='contact-us'),
    path('shop',views.shoppageview,name='shop'),
    
        path('shopfilter/<int:id>',views.shoppageviewfilter,name='shop'),

    path('details/<int:id>',views.detailspageview,name='details'),
    path('cart',views.cartpageview,name='cart'),
    path('contact',views.contactpageview,name='contact'),
    path('create',views.sessioncreate),
    path('display',views.sessiondisplay),
    path('delete',views.sessiondelete),
    path('maildemo',views.mailsenddemo),
    path('mailprocess', views.mailsendprocess),

    #user-login
    path('userlogin',views.userloginpageview),
    path('loginprocess',views.loginpageprocess),
    #path('',views.adminloginpage)

    path('userhome',views.userhome),
    path('userlogout',views.userlogout),

    #change-password
    path('changepassword',views.changepassword),
    path('changepasswordprocess',views.changepasswordprocess),

    #forgot-password
    path('userforgotpassword',views.userforgotpageview),
    path('forgotpageprocess',views.forgotpageprocess),

    path('contactpageprocess',views.contactpageprocess),

    # cart
    path('addtocart/<int:id>',views.addtocart,name="addtocart"),
    path('cartview',views.cartview),
    path('cartremove/<int:id>',views.cartremove),
        path('user-updatecart/<int:id>',views.updatecart),

    #placeorder
    path('placeorder',views.placeorder,name='cartview'),
    path('orderview',views.orderview),
    path('orderdetails/<int:id>',views.orderdetailsview),
    path('orderremove/<int:id>',views.orderremove),

    path('thanks',views.thanks),
    path('checkout', views.checkout, name='checkout'),
    
    path('addfeedback',views.addfeedbackpageview),
    path('addfeedbackpageprocess',views.addfeedbackpageprocess),
    path('feedbackview',views.feedbackview),

    path('addtablebooking',views.addtablebookingpageview),
    path('addtablebookingpageprocess',views.addtablebookingpageprocess),
    path('tablebookingview',views.tablebookingview),
    path('tableremove/<int:id>',views.tableremove),

    path('addhallbooking',views.addhallbookingpageview),
    path('addhallbookingprocess',views.addhallbookingprocess),
    path('hallbookingview',views.hallbookingview),
    path('hallremove/<int:id>',views.hallremove),

    #invoice
    path('invoice/<int:id>',views.invoicepageview,name='invoice'),
    path('viewpackages',views.viewpackages,name='viewpackages'),
    path('custpackage/<int:id>',views.addcustpackage,name='viewpackages'),
    path('addcustpackageprocess',views.addcustpackageprocess,name='viewpackages'),

]
