"""
***Author : Elisée ATIKPO
***Name : Inventaire
"""
from kivymd.app import MDApp #Pour le lancement du code
from kivy.lang import Builder #Pour la gestion des fichier .kv
from kivymd.uix.screenmanager import MDScreenManager # Pour la gestion des different ecran que l'on aura a programmer
from kivymd.uix.screen import MDScreen #Pour les differents ecrans que l'on utilisera
import sqlite3 #Pour la gestions de la base de donné
from kivymd.uix.boxlayout import MDBoxLayout #Joue le role de contenant
from kivymd.uix.gridlayout import MDGridLayout #Joue le role de contenant
from kivymd.uix.button import MDRaisedButton #Joue le role de button
from kivy.clock import Clock #Pour la gestion des repetitions
from kivymd.uix.label import MDLabel #LPour la gestion des textes
from kivymd.uix.list import OneLineListItem #Pour la creation des buttons liste
from kivy.uix.popup import Popup #Pour les fenetres de maissage
from kivymd.uix.textfield import MDTextField #Pour la gestion des entry
from kivymd.uix.dialog import MDDialog #Pour les notifications
from time import strftime #Pour la gestion de la date

Builder.load_file("Pages/Page1.kv") #Association du fichier Page1.kv
Builder.load_file("Pages/Page2.kv")

class Page1(MDScreen): #Deffinition de la classe Page1 qui sera detaille dans Page1.kv
    pass

class Page2(MDScreen):
    pass

class Inv(MDApp): #La methode mere
    def on_start(self): #La premiere fonction qui se lance quand je run Inv
        self.con = sqlite3.connect("base1.db") #La creation de la base de donné si elle existe deja ca se connect a ça sinon ça creer un nouveau et se connect a ça
        self.Caller(1)

    def on_close(self): #La dermier fonction qui s'execute
        self.con.close() #Ferme le data creer
        
    
    def Boutiques(self):
        cur = self.con.cursor()
        listes = cur.execute("SELECT name FROM sqlite_master  WHERE type = 'table'")
        return [liste[0] for liste in listes]
    
    def build(self): # C'est la fonction qui s'execute quand je lance Inv
        self.cr = MDScreenManager()
        List = [Page1,Page2] #La liste des differents ecran qui sont sous la forme de fichier .kv
        for elmt in List:
            self.cr.add_widget(elmt())
        
        return self.cr
    
    #----------- Appeleurs generales des Pages --------
    def Caller(self,Num):
        dic = {1 : self.Go_to_Page1}
        do = dic.get(Num)
        do()
    
    def show(self,text , foncts = None,state = "info"):
        def info():
            Md = MDDialog(
                title = "info",
                text = text
            )

            return Md
        
        def Quest():
            pass
        
        dic = {"info":info , "Quest":Quest}
        do = dic.get(state)()

        do.open()
        
    #--------------------------------------------------

    #------------- Page1 --------------
    def Go_to_Page1(self):
        self.cr.current= "Page1"
        self.List_Buttique()

    def List_Buttique(self):
        List = self.Boutiques()
        Pge = self.root.current_screen.ids.De_page1
        Pge.clear_widgets()#Pour reinitialiser Page
        for elmt in List:
            But = OneLineListItem(
                text = f"[b]{elmt}[/b]",
                on_release = self.Elmt #Je l'ai nomé aissi car maintenant on a affaire avec les Elements
            )
            Pge.add_widget(But)
            
        if not List:
            Lab = OneLineListItem(
                text = "[b]Vide[/b]",
            )
            
            Pge.add_widget(Lab)
        self.page1 = Clock.schedule_once(lambda dt : self.List_Buttique() , 1)
    
    def New_Butique(self,instance):
        Box = MDBoxLayout(
            orientation = "vertical",
            adaptive_height = True,
            size_hint = (.5,.5),
            pos_hint = {"center_x":.5,"center_y":.5},
            spacing = 10,
        )
        Text = MDTextField(
            hint_text = "Nom de la boutique",
            pos_hint = {"center_x":.5},
            size_hint_x = .5,
        )
        Box.add_widget(Text)

        But = MDRaisedButton(
            text = "[b]Enregistrer[/b]",
            size_hint_x = .5,
            pos_hint = {"center_x":.5},
            on_release = lambda e , elmt = Text : self.save1(elmt)
        )
        Box.add_widget(But)

        self.Pop1 = Popup(
            title = "New Boutique",
            content = Box,
            size_hint = (.6,.5)
        )


        self.Pop1.open()
    
    def save1(self,Text):
        if Text.text == "":
            Text.error = True
        
        else:
            self.Pop1.dismiss()
            self.Create_element_Buttique(Text.text)
            self.show(state = "info",text = "Ajout effecté !")

    def New_element_Butique(self,instance):
        Box = MDBoxLayout(
            orientation = "vertical",
            adaptive_height = True,
            spacing = 10,
            size_hint_x = .5,
        )
        List_Entry = []
        But = MDTextField(
                text = str(strftime("%D")),
                halign = "center",
                readonly = True
            )
        List_Entry.append(But)
        Box.add_widget(But)
        
        for elmt in ["Nom du produit:::Exemple:Sardin","Prix unitaire:::Exemple:500","Nombre(Rest):::Exemple:20","Vendu:::Exemple:0","Prix de vente:::Exemple:550"]:
            elmt1 = elmt
            elmt = elmt.split(':::')
            But = MDTextField(
                hint_text = elmt[0],
                helper_text = elmt[1],
                helper_text_mode = "on_focus",
                halign = "center"
            )
            if elmt1 != "Nom du produit:::Exemple:Sardin":
                But.input_filter = "int"

            List_Entry.append(But)
            Box.add_widget(But)
        
        But = MDRaisedButton(
            text = "[b]Enregistrer[/b]",
            size_hint_x = .5,
            pos_hint = {"center_x":.5},
            on_release = lambda e , elmt = List_Entry : self.save(elmt)
        )
        Box.add_widget(But)
        
        self.Pop = Popup(
            title = f"Ajout dans {self.Boutique}",
            content = Box,
            size_hint_x = .5
        )

        self.Pop.open()

    def save(self,List):
        Error = False
        for elmt in List:
            if elmt.text == "":
                elmt.error = True
                Error = True
    
        if not Error:
            self.Pop.dismiss()
            self.ADD_elmt_Boutique([elmt.text for elmt in List],self.Boutique)
            self.show(state = "info",text = "Ajout effectué !")


    def ramification_text(self,text,ram = "_"):
        text2 = text.split(' ')
        text2 = ram.join(text2)

        return text2
    
    def ADD_elmt_Boutique(self,liste,Boutiq):
        cur = self.con.cursor()
        cur.execute(f"Insert into {Boutiq} (satut, Name, prix_un, nbr, vendu, prix_vente) VALUES (?,?,?,?,?,?)",tuple(liste))
        self.con.commit()

    def Create_element_Buttique(self,text):
        cur = self.con.cursor()
        text = self.ramification_text(text)
        cur.execute(f"CREATE TABLE {text} (satut TEXT,Name TEXT,prix_un TEXT,nbr TEXT,vendu TEXT,prix_vente TEXT)")   
    #----------------------------------

    #----------- Page 2 ---------------
    def Elmt(self,instance):
        self.cr.current = "Page2"
        self.Boutique = instance.text[3:-4]
        self.Go_to_Page2()
    
    def Go_to_Page2(self):
        Clock.unschedule(self.page1)
        Liste = ["Liste elements","Ajouter un element","Faire Inventaire","Historique"]
        Pge = self.root.current_screen.ids.De_page2
        Pge.clear_widgets()
        self.root.current_screen.ids.Label_Page1.text = f"[b]{self.Boutique}[/b]"
        for elmt in Liste:
            One = OneLineListItem(
                text = f"[b]{elmt}[/b]",
                on_release = self.appui_Boutique
            )
            Pge.add_widget(One)
    
    def appui_Boutique(self,instance):
        dic = {"[b]Liste elements[/b]":self.Liste,"[b]Ajouter un element[/b]":self.New_element_Butique,"[b]Faire Inventaire[/b]":self.do_Inv,"[b]Historique[/b]":self.History}
        do = dic.get(instance.text)
        do(instance)
    
    def Liste(self): #Faire apres
        """Lis = set()
        cur = self.con.cursor()
        Liste = cur.execute(f"SELECT * form {self.Boutique}")

        self.root.current_screen.ids.cr.current = "Page2"
        Pge = self.root.current_screen.ids.De_page2_page2
        for elmt in Liste:"""
        pass
    
    def do_Inv(self,instance):
        Page  = self.root.current_screen.ids.De_page2_page2_2
        self.root.current_screen.ids.cr.current = "Page2"

        Page.clear_widgets()

        cur = self.con.cursor()
        Liste = cur.execute(f"SELECT * from {self.Boutique}")
        
        LISTE = []
        Do = [f"Date:::{strftime('%D')}","Nom","Prix achat","rest(Nombre)","Vendu","Prix de vente"]
        
        Liste = self.do_ramification(Liste)

        for elmt in Liste:
            Liste1 = []
            for emt in Do:
                if Do.index(emt) == 0:
                    emt = emt.split(":::")
                    But =MDTextField(
                        hint_text = emt[0],
                        text = emt[1],
                        readonly = True,
                    )
                    Page.add_widget(But)
                else:
                    But = MDTextField(
                        hint_text = emt
                    )
                    if Do.index(emt) in [1,2,5,4]:
                        But.text = elmt[Do.index(emt)]
                        self.vendu(int(emt[3]),int(Liste1[3]),But)
                        But.readonly = True
                    
                    Page.add_widget(But)
                Liste1.append(But)
            LISTE.append(Liste1)
    
    def vendu(self,val1 , val2,but):
        try:
            but.text = str(val1-val2)
        except:
            but.error = True

        self.Vendu_verifi = Clock.schedule_once(lambda dt : self.vendu(val1,val2,but),1)

    def save_invent(self,instance):
        Clock.unschedule_once(self.Vendu_verifi)
        pass
            
    def do_ramification(self,Liste):
        for elmt in Liste:
            for elmt2 in Liste:
                if elmt!=elmt2 and elmt[1] == elmt2[1]:
                    Liste.remove(elmt)
        
        return Liste
    
    def History(self,instance):
        pass

    #----------------------------------

Inv().run()  #Lancement du main