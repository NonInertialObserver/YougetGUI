# encoding = utf-8
from typing import Literal

from tkinter import *  # @UnusedWildImport
from tkinter.ttk import *
from tkinter import filedialog

class ProcessBar(object):
    '''a processbar widget'''
    def __init__(self, master, height:int) -> None:
        self.frame = Frame(master=master, height=height)
        self._bar = Frame(master=self.frame, height=height)
        self._bar.configure(width=0)

    def setpro(self, proce:float):
        '''proce:float type,between 0.0-1.0'''
        width = self.frame.winfo_width()
        bar_width = width * proce
        self._bar.configure(width=bar_width)

    def pack(self, *args, **kwargs) -> None:
        '''Pack a widget in the parent widget. Use as options: 
after=widget - pack it after you have packed widget 
anchor=NSEW (or subset) - position widget according togiven direction
before=widget - pack it before you will pack widget 
expand=bool - expand widget if parent size grows 
fill=NONE or X or Y or BOTH - fill widget if widget grows in=
master - use master to contain this widget in_=master - see 'in' option description 
ipadx=amount - add internal padding in x direction 
ipady=amount - add internal padding in y direction 
padx=amount - add padding in x direction 
pady=amount - add padding in y direction 
side=TOP or BOTTOM or LEFT or RIGHT - where to add this widget.'''
        self._bar.pack(side=LEFT,)
        self.frame.pack(*args, **kwargs)

    def setstyle(self, style:str):
        '''set the bar's style,Using TFrame'''
        self._bar.config(style=style)

class LabelWidget(Frame):
    '''a label and subwidget'''
    def __init__(self, master, subwidget:type , label_text:str, widget_width:int=None, 
                 subwidget_kwargs:dict={}, **kwargs) -> None:
        super().__init__(master=master, **kwargs)
        self.value = StringVar()
        self.label = Label(self, text=label_text)
        self.subwidget = subwidget(self, width=widget_width, 
                                   textvariable=self.value, **subwidget_kwargs)

    def pack(self, *args, **kwargs) -> None:
        '''Pack a widget in the parent widget. Use as options:
after=widget - pack it after you have packed widget
anchor=NSEW (or subset) - position widget according togiven direction
before=widget - pack it before you will pack widget
expand=bool - expand widget if parent size grows
fill=NONE or X or Y or BOTH - fill widget if widget grows in=
master - use master to contain this widget in_=master - see 'in' option description
ipadx=amount - add internal padding in x direction
ipady=amount - add internal padding in y direction
padx=amount - add padding in x direction
pady=amount - add padding in y direction
side=TOP or BOTTOM or LEFT or RIGHT - where to add this widget.'''
        self.label.pack(side=LEFT)
        self.subwidget.pack(side=LEFT, padx=5)
        super().pack(*args, **kwargs)

class LabelEntryButton(Frame):
    '''a label, entry and button widget'''
    def __init__(self, master, label_text:str, entry_width:int=None, button_text:str=None) -> None:
        super().__init__(master=master)
        self.value = StringVar()
        self.label = Label(self, text=label_text)
        self.entry = Entry(self, width=entry_width, textvariable=self.value)
        self.button = Button(self, text=button_text)

    def pack(self, *args, **kwargs) -> None:
        '''Pack a widget in the parent widget. Use as options:
after=widget - pack it after you have packed widget
anchor=NSEW (or subset) - position widget according togiven direction
before=widget - pack it before you will pack widget
expand=bool - expand widget if parent size grows
fill=NONE or X or Y or BOTH - fill widget if widget grows in=
master - use master to contain this widget in_=master - see 'in' option description
ipadx=amount - add internal padding in x direction
ipady=amount - add internal padding in y direction
padx=amount - add padding in x direction
pady=amount - add padding in y direction
side=TOP or BOTTOM or LEFT or RIGHT - where to add this widget.'''
        self.label.pack(side=LEFT)
        self.entry.pack(side=LEFT, padx=5,fill=X,expand=True)
        self.button.pack(side=LEFT, padx=5)
        super().pack(*args, **kwargs)

    def callback(self, func):
        '''set button's command'''
        self.button.config(command=func)
        return func

class RasioButtonGroup(Frame):
    '''a group of radio buttons'''
    def __init__(self, master, label_text:str, options:list) -> None:
        super().__init__(master=master)
        self.value = StringVar()
        self.label = Label(self, text=label_text)
        self.buttons = []
        for option in options:
            button = Radiobutton(self, text=option, variable=self.value, value=option)
            self.buttons.append(button)

    def pack(self, *args, **kwargs) -> None:
        '''Pack a widget in the parent widget. Use as options:
after=widget - pack it after you have packed widget
anchor=NSEW (or subset) - position widget according togiven direction
before=widget - pack it before you will pack widget
expand=bool - expand widget if parent size grows
fill=NONE or X or Y or BOTH - fill widget if widget grows in=
master - use master to contain this widget in_=master - see 'in' option description
ipadx=amount - add internal padding in x direction
ipady=amount - add internal padding in y direction
padx=amount - add padding in x direction
pady=amount - add padding in y direction
side=TOP or BOTTOM or LEFT or RIGHT - where to add this widget.'''
        self.label.pack(side=LEFT)
        for button in self.buttons:
            button.pack(side=LEFT, padx=5)
        super().pack(*args, **kwargs)

class LabelCombobox(Frame):
    '''a label and combobox widget'''
    def __init__(self, master, label_text:str, combo_values:list) -> None:
        super().__init__(master=master)
        self.value = StringVar()
        self.label = Label(self, text=label_text)
        self.combo = Combobox(self, values=combo_values, textvariable=self.value)

    def pack(self, *args, **kwargs) -> None:
        '''Pack a widget in the parent widget. Use as options:
after=widget - pack it after you have packed widget
anchor=NSEW (or subset) - position widget according togiven direction
before=widget - pack it before you will pack widget
expand=bool - expand widget if parent size grows    
fill=NONE or X or Y or BOTH - fill widget if widget grows in=
master - use master to contain this widget in_=master - see 'in' option description
ipadx=amount - add internal padding in x direction
ipady=amount - add internal padding in y direction
padx=amount - add padding in x direction
pady=amount - add padding in y direction
side=TOP or BOTTOM or LEFT or RIGHT - where to add this widget.'''
        self.label.pack(side=LEFT)
        self.combo.pack(side=LEFT, padx=5)
        super().pack(*args, **kwargs)

class CheckbtnWidget(Frame):
    '''a checkbutton and subwidget'''
    def __init__(self, master,subwidget:type, check_text:str, widget_width:int) -> None:
        super().__init__(master=master)
        self.value = StringVar()
        self.picked = BooleanVar()
        self.check = Checkbutton(self, text=check_text, variable=self.picked)
        self.entry = subwidget(self, textvariable=self.value, width=widget_width)

    def pack(self, *args, **kwargs) -> None:
        '''Pack a widget in the parent widget. Use as options:
after=widget - pack it after you have packed widget
anchor=NSEW (or subset) - position widget according togiven direction
before=widget - pack it before you will pack widget
expand=bool - expand widget if parent size grows
fill=NONE or X or Y or BOTH - fill widget if widget grows in=
master - use master to contain this widget in_=master - see 'in' option description
ipadx=amount - add internal padding in x direction
ipady=amount - add internal padding in y direction
padx=amount - add padding in x direction
pady=amount - add padding in y direction
side=TOP or BOTTOM or LEFT or RIGHT - where to add this widget.'''
        self.check.pack(side=LEFT)
        self.entry.pack(side=LEFT, padx=5, expand=True, fill=X)
        super().pack(*args, **kwargs)
    
    @property
    def val(self):
        if self.picked.get():
            return self.value.get()
        else:
            return None

class FileChooser(Frame):
    '''a file chooser widget'''
    def __init__(self, master, #label_text:str,
                  choose_type:Literal["file", "folder", "saveas"]="file",
                  file_type:str=None, textvariable: StringVar=None, **kwargs) -> None:
        super().__init__(master, **kwargs)
        self.value = textvariable if textvariable else StringVar()
        self.choose_type = choose_type
        self.file_type = file_type
        # self.label = Label(self, text=label_text)
        self.entry = Entry(self, textvariable=self.value)
        self.button = Button(self, text='...', command=self.pick, width=5)

    def pack(self, *args, **kwargs) -> None:
        '''Pack a widget in the parent widget. Use as options:
after=widget - pack it after you have packed widget
anchor=NSEW (or subset) - position widget according togiven direction
before=widget - pack it before you will pack widget
expand=bool - expand widget if parent size grows
fill=NONE or X or Y or BOTH - fill widget if widget grows in=
master - use master to contain this widget in_=master - see 'in' option description
ipadx=amount - add internal padding in x direction
ipady=amount - add internal padding in y direction
padx=amount - add padding in x direction
pady=amount - add padding in y direction
side=TOP or BOTTOM or LEFT or RIGHT - where to add this widget.'''
        # self.label.pack(side=LEFT)
        self.entry.pack(side=LEFT, padx=5, expand=True, fill=X)
        self.button.pack(side=LEFT, padx=5)
        super().pack(*args, **kwargs)

    def pick(self):
        '''open file chooser dialog'''
        if self.choose_type == "file":
            filename = filedialog.askopenfilename(filetypes=[(self.file_type, '*.' + self.file_type)]
                                              if self.file_type else [])
        elif self.choose_type == "folder":
            filename = filedialog.askdirectory()
        elif self.choose_type == "saveas":
            filename = filedialog.asksaveasfilename(defaultextension='.' + self.file_type if self.file_type else '')
        else:
            raise ValueError("Invalid choose_type: {}".format(self.choose_type))
        self.entry.delete(0, END)
        self.entry.insert(0, filename)
        self.value.set(filename)

# LabelFrame has been built-in

if __name__ == '__main__':
    root = Tk()
    root.geometry('400x300')
    pro_bar = ProcessBar(root, height=20)
    pro_bar.pack(pady=10)
    pro_bar.setpro(0.5)
    label_entry = LabelWidget(root, Entry, label_text='Name:', widget_width=20)
    label_entry.pack(side = TOP)

    label_entry_button = LabelEntryButton(root, label_text='Email:', entry_width=20, button_text='Submit')
    label_entry_button.pack(pady=10)

    radio_group = RasioButtonGroup(root, label_text = 'Gender:', options = ['Male', 'Female', 'Other'])
    radio_group.pack(pady=10)

    label_combo = LabelCombobox(root, label_text='Country:', combo_values=['USA', 'Canada', 'UK'])
    label_combo.pack(pady=10)

    check_entry = CheckbtnWidget(root, Entry, check_text='Subscribe to newsletter', widget_width=20)
    check_entry.pack(pady=10)

    file_entry = LabelWidget(root, FileChooser, label_text='File:', 
                             subwidget_kwargs={'choose_type': 'folder'}, widget_width=20)
    file_entry.pack(pady=10)

    @label_entry_button.callback
    def callback():
        print(label_entry.value.get())
        print(label_entry_button.value.get())
        print(radio_group.value.get())
        print(label_combo.value.get())
        print(check_entry.value.get())
        print(file_entry.value.get())

    root.mainloop()