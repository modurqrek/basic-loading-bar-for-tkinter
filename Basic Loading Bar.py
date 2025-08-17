import tkinter as tk

def Loading(i=0):
   length=50
   if i<=length:
      percent=int((i/length)*100)
      bar="="*i+" "*(length-i)
      loading_label.config(text="("+bar+") "+str(percent)+"%")
      root.after(120,Loading,i+1)
   else:
      loading_label.config(text="Finished install")

root=tk.Tk()

loading_label=tk.Label(root,text="")
loading_label.pack()

Loading()
root.mainloop()