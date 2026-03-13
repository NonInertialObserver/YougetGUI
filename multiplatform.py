# -*- encoding=utf-8 -*-

import os,platform,subprocess

def open_file(file_path):
    '''open a file. use in multiplatform'''
    file_path = os.path.realpath(file_path)
    if platform.system() == "Windows":
        os.startfile(file_path)
    elif platform.system() == "Darwin":  # macOS
        os.system(f'open "{file_path}"')
    elif platform.system() == "Linux":
        os.system(f'xdg-open "{file_path}"')

def open_folder(folder_path):
    '''open a filefolder. use in multiplatform'''
    system_name = platform.system()
    if system_name == 'Windows':
        os.startfile(folder_path)
    elif system_name == 'Darwin':  # macOS
        subprocess.Popen(['open', folder_path])
    elif system_name == 'Linux':
        subprocess.Popen(['xdg-open', folder_path])
    else:
        raise OSError('Unsupported operating system: ' + system_name)
