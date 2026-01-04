import feedparser
import os
import json
import tkinter as tk
from ctypes import windll

STORAGE = os.path.join(os.getenv('APPDATA'), "ReasonablySimpleSyndication")
    

root = tk.Tk()
root.title("RSS Generator")
windll.shcore.SetProcessDpiAwareness(1) #Override DPI settings to prevent textbox blurriness.
tk.Label(root,text="Enter links to RSS feeds, one per line. Textbox will be automatically populated if a pre-existing sites.json is found.").pack(side='bottom')
text = tk.Text(root,wrap="none",font=("Consolas",12))
text.pack(side='bottom')

try:
    with open(os.path.join(STORAGE,"sites.json"),'r') as site_file:
        site_list = json.load(site_file)
    text.insert('end','\n'.join([site['link'] for site in site_list.values()]))
except FileNotFoundError:
    site_list = {}

def generate_site_list(*args):
    sites = text.get('1.0','end-1c').split('\n')
    #There could be an optimization to check if sites are already in the list, but it's probably unnecessary at the moment.
    root.destroy()
    
    #if nothing was entered into the textbox, don't do anything.
    if not sites: return

    for site in sites:
        parsed_site = feedparser.parse(site)
        if parsed_site['bozo']:
            print(f"RSS for site {site} is malformed; skipping.")
            continue
        site_list[parsed_site['feed']['title']] = {'link':site,'latestEntry':""}
    with open(os.path.join(STORAGE,"sites.json"),'w') as site_file:
        json.dump(site_list,site_file)

#root.protocol("WM_DELETE_WINDOW",generate_site_list)
root.mainloop()