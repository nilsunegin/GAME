from tkinter import*
import random
from tkinter import messagebox

class Game:
    
    def __init__(self):
        self.root=Tk()
        self.root.title("Rock Paper Scissors Game")
        self.root.config(bg="#53868b")
        self.root.geometry("400x300")
        self.chance=5
        self.user_score=0
        self.computer_score=0
        self.choices=["sang","Kaghaz","gheychi"]
        self.label1=Label(self.root,text="sang kaghaz gheychi?va baraye kharej shodan az bazi q benevisid",bg="#53868b",fg="white")
        self.label1.pack(pady=10)
        self.entry=Entry(self.root)
        self.entry.pack(pady=10)
        self.btn=Button(self.root,text="check",command=self.check_result)
        self.btn.pack(pady=10)
        self.label2=Label(self.root,text="",bg="#53868b",fg="white")
        self.label2.pack(pady=10)
        self.result=Label(self.root,text="",bg="#53868b",fg="white")
        self.result.pack(pady=10)
        self.score=Label(self.root,text="",bg="#53868b",fg="white")
        self.score.pack(pady=10)
        
        self.root.mainloop()
    def get_score_text(self):
        return f"shoma {self.user_score}  computer {self.computer_score} shans baghimande {self.chance}"
    def update_score(self):
        self.score.config(text=self.get_score_text())


    def check_result(self):
        
        n=self.entry.get().lower()
            
    
            

        self.entry.delete(0,END)

        if n=="q":
            self.root.destroy()
            return
        elif n not in self.choices:
            messagebox.showwarning("vared kardan maghadir dorost elzami ast")

        random_choice=random.randint(0,2)
        self.computer=self.choices[random_choice]
        self.label2.config(text=f"enekhab comuter {self.computer}boode ast")
        if n==self.computer:
            self.result.config(text="moshabeh bood az aval boro")
        elif n=="sang" and self.computer=="gheychi":
            self.result.config(text="afarin to bordi")
            self.user_score+=1
            self.score.config(text=f"shoma{self.user_score}     computer{self.computer_score}")
            self.chance-=1
        elif n=="kaghaz" and self.computer=="sang":
            self.result.config(text="afarin to bordi")
            self.user_score+=1
            self.score.config(text=f"shoma{self.user_score}     computer{self.computer_score}")
            self.chance-=1
        elif n=="gheychi" and self.computer=="kaghaz":
            self.result.config(text="afarin to bordi")
            self.user_score+=1
            self.score.config(text=f"shoma{self.user_score}     computer{self.computer_score}")
            self.chance-=1
        else:
            self.result.config(text="computer bord")
            self.computer_score+=1
            self.score.config(text=f"shoma{self.user_score}     computer{self.computer_score}")
        
            self.chance-=1
        self.update_score()

        if self.chance==0:
            final_message=""
            if self.user_score>self.computer_score:
                final_message=" shoma barande nahayi hastid"
            elif self.user_score==self.computer_score:
                final_message="mosavi shodid"
            else:
                final_message="shoma bakhtid"
            self.btn.config(state=DISABLED)
            self.entry.config(state=DISABLED)
            self.root.after(5000,self.root.destroy)

        

            
        

        
Game()

