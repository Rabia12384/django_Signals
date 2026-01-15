from django.contrib.auth.models import User
from django.contrib.auth.signals import user_logged_in,user_logged_out,user_login_failed
from django.dispatch import receiver
from django.db.models.signals import pre_init,pre_save,pre_delete,post_init,post_save,post_delete,pre_migrate,post_migrate
from django.core.signals import request_started,request_finished,got_request_exception
from django.db.backends.signals import connection_created

                    #user_logged_in
# @receiver(user_logged_in,sender=User)
# def login_success(sender,request,user,**kwargs):
#     print("----------------")
#     print("Login-in signals......Run intro...")
#     print("User:",user)
#     print("Sender:",sender)
#     print("Request:",request)
#     print("User Password:",user.password)
#     print(f"Kwargs:{kwargs}")
# # user_logged_in.connect( login_success,sender=User)


#                   #user_logged_out
# @receiver(user_logged_out,sender=User)
# def logout_success(sender,request,user,**kwargs):
#     print("----------------")
#     print("Logout-signals......Run intro...")
#     print("User:",user)
#     print("Sender:",sender)
#     print("Request:",request)
#     print("User Password:",user.password)
#     print(f"Kwargs:{kwargs}")
# # user_logged_out.connect( logout_success,sender=User)


#              #user_login_failed
# @receiver(user_login_failed)
# def login_failed(sender,request,credentials,**kwargs):
#     print("----------------")
#     print("Login failed-signals......Run intro...")
#     print("Sender:",sender)
#     print("Request:",request)
#     print("Credentials:",credentials)
#     print(f"Kwargs:{kwargs}")
# # user_login_failed.connect(login_failed)



             #MODEL SIGNALS
#pre_save  
# @receiver(pre_save,sender=User)
# def at_beginning_save(sender,instance,**kwargs):
#     print("----------------")
#     print("Pre save signal")
#     print("Sender:",sender)
#     print("Instance:",instance)
#     print(f"Kwargs:{kwargs}")
#pre_save.connect( at_beginning_save ,sender=User)

#post_save
# @receiver(post_save,sender=User)
# def at_ending_save(sender,instance,created,**kwargs):
#     if created:
#       print("----------------")
#       print("Post save signal")
#       print("New record")
#       print("Sender:",sender)
#       print("Instance:",instance)
#       print(f"Kwargs:{kwargs}")
#     else:
#       print("----------------")
#       print("Post save signal")
#       print("Update record")
#       print("Sender:",sender)
#       print("Instance:",instance)
#       print("created:",created)
#       print(f"Kwargs:{kwargs}") 
# #post_save.connect(beginning_save ,sender=User)


# #pre_delete  
# @receiver(pre_delete,sender=User)
# def at_beginning_delete(sender,instance,**kwargs):
#     print("----------------")
#     print("Pre delete signal")
#     print("Sender:",sender)
#     print("Instance:",instance)
#     print(f"Kwargs:{kwargs}")
# #pre_save.connect( at_beginning_delete ,sender=User)


# #post_delete  
# @receiver(post_delete,sender=User)
# def at_ending_delete(sender,instance,**kwargs):
#     print("----------------")
#     print("Post delete signal")
#     print("Sender:",sender)
#     print("Instance:",instance)
#     print(f"Kwargs:{kwargs}")
# #post_save.connect(at_ending_delete,sender=User)



# #pre_init
# @receiver(pre_init,sender=User)
# def at_beginning_init(sender,*args,**kwargs):
#     print("----------------")
#     print("Pre init signal")
#     print("Sender:",sender)
#     print(f"args:{args}")
#     print(f"Kwargs:{kwargs}")
# #pre_init.connect( at_beginning_init ,sender=User)


# #post_init
# @receiver(post_init,sender=User)
# def at_beginning_init(sender,*args,**kwargs):
#     print("----------------")
#     print("Post init signal")
#     print("Sender:",sender)
#     print(f"args:{args}")
#     print(f"Kwargs:{kwargs}")
# #post_init.connect( at_ending_delete ,sender=User)


#pre_migrate
# @receiver(pre_migrate,sender=User)
# def before_install_app(sender,app_config,verbosity,interactive,using,plan,apps,**kwargs):
#     print("----------------")
#     print("Pre migrate signal")
#     print("Sender:",sender)
#     print("app_config",app_config)
#     print("Verbosity:",verbosity)
#     print("Interactive:",interactive)
#     print("using:",using)
#     print("plans:",plan)
#     print("Apps:",apps)
#     print(f"Kwargs:{kwargs}")
# #pre_migrate.connect(before_install_app,sender=User)


# #post_migrate
# @receiver(post_migrate,sender=User)
# def after_install_app(sender,app_config,verbosity,interactive,using,plan,apps,**kwargs):
#     print("----------------")
#     print("Post migrate signal")
#     print("Sender:",sender)
#     print("app_config",app_config)
#     print("Verbosity:",verbosity)
#     print("Interactive:",interactive)
#     print("using:",using)
#     print("plans:",plan)
#     print("Apps:",apps)
#     print(f"Kwargs:{kwargs}")
# #post_migrate.connect(after_install_app,sender=User)



#             #requestand response signals

# @receiver(request_started)
# def at_beginning_request(sender,environ,**kwargs):
#     print("-------------")
#     print("at beginning request")
#     print("sender:",sender)
#     print("environ:",environ)
#     print("kwargs:",kwargs)
# #request_started.connect(at_beginning_request)

# #request_finished
# @receiver(request_finished)
# def at_ending_request(sender,environ,**kwargs):
#     print("-------------")
#     print("at ending request")
#     print("sender:",sender)
#     print("environ:",environ)
#     print("kwargs:",kwargs)
# #request_finished.connect(at_ending_request)

# #got_request_exception
# @receiver(got_request_exception)
# def at_req_excep(sender,environ,**kwargs):
#     print("-------------")
#     print("at request exception ")
#     print("sender:",sender)
#     print("environ:",environ)
#     print("kwargs:",kwargs)
# #got_request_exception.connect(at_req_excep)


           #database wrapper
#connection_created
@receiver(connection_created)
def conn_db(sender,connection,**kwargs):
    print("Initial connection to the database")
    print("Sender",sender)
    print("Connection",connection)
    print("kwargs",kwargs)
#connection_created.connect(conn_db)