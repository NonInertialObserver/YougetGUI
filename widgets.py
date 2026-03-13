
from tkinter import *  # @UnusedWildImport
from tkinter.ttk import *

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

class LabelEntry(Frame):
    '''a label and entry widget'''
    def __init__(self, master, label_text:str, entry_width:int) -> None:
        super().__init__(master=master)
        self.value = StringVar()
        self.label = Label(self, text=label_text)
        self.entry = Entry(self, width=entry_width, textvariable=self.value)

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
        self.entry.pack(side=LEFT, padx=5)
        super().pack(*args, **kwargs)

class LabelEntryButton(Frame):
    '''a label, entry and button widget'''
    def __init__(self, master, label_text:str, entry_width:int, button_text:str) -> None:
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
        self.entry.pack(side=LEFT, padx=5)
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

class CheckbtnEntry(Frame):
    '''a checkbutton and entry widget'''
    def __init__(self, master, check_text:str, entry_width:int) -> None:
        super().__init__(master=master)
        self.value = StringVar()
        self.picked = BooleanVar()
        self.check = Checkbutton(self, text=check_text, variable=self.picked)
        self.entry = Entry(self, textvariable=self.value, width=entry_width)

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

# LabelFrame has been built-in

if __name__ == '__main__':
    root = Tk()
    root.geometry('400x300')
    pro_bar = ProcessBar(root, height=20)
    pro_bar.pack(pady=10)
    pro_bar.setpro(0.5)
    label_entry = LabelEntry(root, label_text='Name:', entry_width=20)
    label_entry.pack(side = TOP)

    label_entry_button = LabelEntryButton(root, label_text='Email:', entry_width=20, button_text='Submit')
    label_entry_button.pack(pady=10)

    radio_group = RasioButtonGroup(root, label_text = 'Gender:', options = ['Male', 'Female', 'Other'])
    radio_group.pack(pady=10)

    label_combo = LabelCombobox(root, label_text='Country:', combo_values=['USA', 'Canada', 'UK'])
    label_combo.pack(pady=10)

    check_entry = CheckbtnEntry(root, check_text='Subscribe to newsletter', entry_width=20)
    check_entry.pack(pady=10)

    @label_entry_button.callback
    def callback():
        print(label_entry.value.get())
        print(label_entry_button.value.get())
        print(radio_group.value.get())
        print(label_combo.value.get())
        print(check_entry.val)

    root.mainloop()