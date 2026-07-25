from tkinter import *
from PIL import Image,ImageTk

class Game:
    def __init__(self,root):
        self.root=root
        self.root.title('Zoo Animals Identificaition Game')
        
        self.answers=['Panda','Tiger','Elephant','Lion']
        self.image_number=0
        #Displays the image number at the bottom right corner
        self.image_number_lab=Label(self.root,text=f'Image {self.image_number+1} of {len(self.answers)}',relief=SUNKEN,anchor=E)
        self.image_number_lab.grid(row=4,column=0,columnspan=6,sticky=W+E)
        #List to store selected option
        self.option_selected=['None']*len(self.answers)
        
        self.option_1=['Lion','Panda','Elephant','Tiger']
        self.option_2=['Elephant','Tiger','Lion','Panda']
        self.option_3=['Tiger','Elephant','Panda','Lion']
        self.option_4=['Panda','Lion','Tiger','Elephant']
        #Taking images in a list
        self.images=[ImageTk.PhotoImage(Image.open(i+'.png')) for i in self.answers]
        
        self.lab=Label(image=self.images[self.image_number])
        self.lab.grid(row=0,column=0,columnspan=6)
        
        self.radio_variable=StringVar(value='None')
        #Options Display for selection of answer
        self.choice_1=Radiobutton(self.root,text=self.option_1[self.image_number],variable=self.radio_variable,value=self.option_1[self.image_number])
        self.choice_2=Radiobutton(self.root,text=self.option_2[self.image_number],variable=self.radio_variable,value=self.option_2[self.image_number])
        self.choice_3=Radiobutton(self.root,text=self.option_3[self.image_number],variable=self.radio_variable,value=self.option_3[self.image_number])
        self.choice_4=Radiobutton(self.root,text=self.option_4[self.image_number],variable=self.radio_variable,value=self.option_4[self.image_number])
        #Placing the options at a specific location on the widget
        self.choice_1.grid(row=1,column=2)
        self.choice_2.grid(row=1,column=3)
        self.choice_3.grid(row=2,column=2)
        self.choice_4.grid(row=2,column=3)
        #Previous & Next Buttons
        self.previous=Button(self.root,text='Previous',command=self.back)
        self.next=Button(self.root,text='  Next  ',command=self.next_img)
        #Placing the options at a specific location on the widget
        self.previous.grid(row=3,column=0,columnspan=2)
        self.next.grid(row=3,column=4,columnspan=2)
        #To display end of images
        self.warning=Label(self.root,text='')
        self.warning.grid(row=3,column=2,columnspan=2)

    def back(self):
    
        if self.image_number==0:
            self.warning.config(text='Previous image not found',bg='Red')
        else:
            self.warning.config(text='',bg='#F0F0F0')#To remove the red color in the background
            #Stores the options selected in the current question
            self.option_selected[self.image_number]=self.radio_variable.get()
            self.image_number-=1
            self.image_number_lab.config(text=f'Image {self.image_number+1} of {len(self.answers)}')
            #Displays previous image
            self.lab.config(image=self.images[self.image_number])
            #Displays previous options
            self.radio_variable.set(self.option_selected[self.image_number])
            self.choice_1.config(text=self.option_1[self.image_number],value=self.option_1[self.image_number])
            self.choice_2.config(text=self.option_2[self.image_number],value=self.option_2[self.image_number])
            self.choice_3.config(text=self.option_3[self.image_number],value=self.option_3[self.image_number])
            self.choice_4.config(text=self.option_4[self.image_number],value=self.option_4[self.image_number])
            
        return
    
    def verify(self):
        #Removes options
        self.choice_1.destroy()
        self.choice_2.destroy()
        self.choice_3.destroy()
        self.choice_4.destroy()
        
        self.lab.grid_forget()
        #Removes Previous, Next & Submit Buttons
        self.submit.grid_forget()
        self.previous.grid_forget()
        self.next.grid_forget()
        
        self.warning.config(text='',bg='#F0F0F0')#To remove the red color in the background
        
        self.score=0
        
        for i,j,k in zip(self.answers,self.option_selected,range(len(self.answers))):
            if i==j:
                self.score+=1
                #Displays what the user selected vs the actual answer
            Label(self.root,text=f'You selected {j}, Actual answer {i}',font=('Times New Roman',14)).grid(row=k,column=0)
        #Displays Score
        Label(self.root,text=f'Score:{self.score}/{len(self.answers)}',relief=SUNKEN,font=('Aptos',20,'bold')).grid(row=len(self.answers),column=0,columnspan=3,sticky=W+E)
        return
    def next_img(self):
        
        if self.image_number==len(self.answers)-1:
            self.warning.config(text='No more images left',bg='Red')
            #Stores the option selected in the previous question
            self.option_selected[self.image_number]=self.radio_variable.get()
            
            self.submit=Button(self.root,text='Submit',command=self.verify)
            self.submit.grid(row=4,column=2,columnspan=2)
        else:
            self.warning.config(text='',bg='#F0F0F0')#To remove the red color in the background
            #Stores the option selected in the previous question
            self.option_selected[self.image_number]=self.radio_variable.get()
            self.image_number+=1
            self.image_number_lab.config(text=f'Image {self.image_number+1} of {len(self.answers)}')
            #Displays Next image
            self.lab.config(image=self.images[self.image_number])
            #Displays next options
            if self.option_selected[self.image_number]=='None':
                self.radio_variable.set('None')
            else:
                self.radio_variable.set(self.option_selected[self.image_number])
            self.choice_1.config(text=self.option_1[self.image_number],value=self.option_1[self.image_number])
            self.choice_2.config(text=self.option_2[self.image_number],value=self.option_2[self.image_number])
            self.choice_3.config(text=self.option_3[self.image_number],value=self.option_3[self.image_number])
            self.choice_4.config(text=self.option_4[self.image_number],value=self.option_4[self.image_number])
        return

    
if __name__=='__main__':
    root=Tk()
    obj=Game(root)
    root.mainloop()
