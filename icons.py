# -*- encoding=utf-8 -*-

import json
from tkinter import *  

from PIL import Image, ImageTk

def pt16(img_path:str)->PhotoImage:
    img_open= Image.open(img_path)
    max_size=(24,24)
    img_open.thumbnail(max_size)
    return ImageTk.PhotoImage(img_open)

class IconMap(dict):
    '''The main list of icon'''
    def __init__(self,iconpath='./icons/')->None:
        dict.__init__(self)
        self.iconpath=iconpath
        with open(iconpath+'index.json', encoding='utf-8') as jsonfile:
            self.iconlist=json.loads(jsonfile.read())

    def __missing__(self,key):
        '''when new icons were attend'''
        try:
            newfilename=self.iconlist[key]
        except (KeyError,TypeError):
            raise KeyError("Key %s not found"%str(key))
        newicon=pt16(self.iconpath+newfilename)
        self[key]=newicon
        return self[key]

if __name__ == '__main__' :
    aaa=IconMap()
    import tkinter
    aa=tkinter.Tk()
    b=tkinter.Label(master=aa,image=aaa['SETTING'])
    b.pack()
    aa.mainloop()
else:
    iconmap=IconMap()
    