# import statements
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
import sys

# Determine if the json file is present

file_exist = os.path.exists("html.json")
class WebSite:
  def __init__(self, has_file: bool): # Branching constructor method
    if(has_file):
      with open("html.json", "r") as f:
        data = json.load(f)
        self.title = data["title"]
        self.content = []
        for item in data["content"]:
          html_tag = item["tag"]
          text = item["text"]
          self.content.append(f"{html_tag},{text}")
        self.style = {"bg": data["style"][0],
                      "font_color": data["style"][1],
                      "font": data["style"][2]}
    else:
      self.title = ""
      self.content = []
      self.style = {"bg": None, "font_color": None, "font": None}
  
  def wipe_site(self): # To remove the input from the GUI
    self.title = ""
    self.content = []
    self.style = {"bg": None, "font_color": None, "font": None}

  def set_Title(self, title):
    self.title = title
  
  def verify_li(self, x): # To make sure that 'li's are used correctly
    html_tag, text = self.content[x].split(",")
    if html_tag in ("ol", "ul"):
      return True
    elif html_tag != "li":
      return False
    else:
      return self.verify_li(x - 1)
  


  def add_Content(self, html_tag, text):
    self.content.append(f"{html_tag},{text}")
  
  def add_style(self, key, value):
    self.style[key] = value
  
  def get_title(self):
    return self.title
  
  def get_body(self):
    site_body = []
    for item in self.content:
      html_tag, text = item.split(",")
      site_body.append({"tag": html_tag, "text": text})
      
    return site_body
  
  def get_style(self):
    style_array = [self.style["bg"], self.style["font_color"], self.style["font"]]
    return style_array
  
  # Write user input into JSON file

  def write_JSON(self):
    website_title = self.get_title()
    website_content = self.get_body()
    website_style = self.get_style()

    data = {
      "title": website_title,
      "content": website_content,
      "style": website_style
    }
    with open("html.json", "w") as f:
      json.dump(data, f) 

# Convert json data into valid HTML code

def json_to_html(json_file, html_file ="index.html"):
  with open(json_file, "r") as f:
    data = json.load(f)
    title = data["title"]
    style = data["style"]
    bg, font_color, font = style
    css = f"body {{ background-color: {bg}; color: {font_color}; font-family: {font}; }}"
    body = ""
    in_a_list = False
    list_start_index = 0
    list_tag = ""
    for item in data["content"]:
      html_tag = item["tag"]
      text = item["text"]
      if html_tag in ["ul", "ol"]:
        if in_a_list:
          body += f"</{list_tag}>\n"
        in_a_list= True
        list_tag = html_tag
        body += f"<{list_tag}>\n"
      elif html_tag == "li":
        if in_a_list:
          body += f"<{html_tag}>{text}</{html_tag}>\n"
      else:
        if in_a_list:
          body += f"</{list_tag}>\n"
          in_a_list = False
        body += f"<{html_tag}>{text}</{html_tag}>\n"

  html_code = f"""<!DOCTYPE html>
  <html>
  <head>
    <title>{title}</title>
    <style>
    {css}
    </style>
  </head>
  <body>
    {body}
  </body>
  </html>
  """
  with open(html_file, "w") as f:
    f.write(html_code)
  
index = WebSite(file_exist) # create an object of the WebSite class

# Creates GUI

root = tk.Tk()
root.title("Static Website Builder")

tk.Label(root, text = "Website Title:").grid(row=0, column=0, sticky="w")
title_entry = tk.Entry(root, width=40)
title_entry.grid(row=0, column=1)
title_entry.insert(0, index.title)



tk.Label(root, text="Add Secction").grid(row=1, column=0, sticky="w")
tag_var = tk.StringVar()
tag_dropdown = ttk.Combobox(root, textvariable=tag_var, values=["h1","h2","ol","ul","li","p"])
tag_dropdown.grid(row=1, column=1)

text_entry = tk.Entry(root, width = 40)
text_entry.grid(row=2,column=1)

content_listbox = tk.Listbox(root, width=60, height=10)
content_listbox.grid(row=3, column=0, columnspan=2)
for item in index.content:
    html_tag, text = item.split(",")
    content_listbox.insert(tk.END, f"<{html_tag}> {text}")

# Allow user to add more sections to their website

def add_section():
  tag = tag_var.get()
  text = text_entry.get()
  if not tag or not text:
    messagebox.showerror("Error", "Please select a tag and enter text.")
    return
  if tag == "li" and not index.verify_li(len(index.content) - 1):
    messagebox.showerror("Error", "You must add an ol/ul before li.")
    return
  index.add_Content(tag, text)
  content_listbox.insert(tk.END, f"<{tag}> {text}")
  text_entry.delete(0, tk.END)

tk.Button(root, text="Add Section", command=add_section).grid(row=2, column=0)

# Style Options
tk.Label(root, text="Background Color:").grid(row=4, column=0, sticky="w")
bg_var = tk.StringVar(value=index.style["bg"])
bg_dropdown = ttk.Combobox(root, textvariable=bg_var,
                           values=["black","white","red","green","blue"])
bg_dropdown.grid(row=4, column=1)

tk.Label(root, text="Font Color:").grid(row=5, column=0, sticky="w")
font_color_var = tk.StringVar(value=index.style["font_color"])
font_color_dropdown = ttk.Combobox(root, textvariable=font_color_var,
                                   values=["black","white","red","green","blue"])
font_color_dropdown.grid(row=5, column=1)

tk.Label(root, text="Font:").grid(row=6, column=0, sticky="w")
font_var = tk.StringVar(value=index.style["font"])
font_dropdown = ttk.Combobox(root, textvariable=font_var,
                             values=["Arial","Times New Roman","Courier New"])
font_dropdown.grid(row=6, column=1)



# Save Button -- Overwrites JSON/HTML file with new selections

def save_site():
    index.set_Title(title_entry.get())
    if bg_var.get() == font_color_var.get():
        messagebox.showerror("Error", "Font color cannot be same as background.")
        return
    index.add_style("bg", bg_var.get())
    index.add_style("font_color", font_color_var.get())
    index.add_style("font", font_var.get())
    index.write_JSON()
    json_to_html("html.json")
    messagebox.showinfo("Saved", "Website saved to html.json and index.html")

tk.Button(root, text="Save Website", command=save_site, fg="green").grid(row=7, column=0, columnspan=2)
# Delete Button -- To wipe user input
def wipe_content():
    index.wipe_site()
    title_entry.delete(0, tk.END)
    content_listbox.delete(0, tk.END)
    bg_var.set("")
    font_color_var.set("")
    font_var.set("")
    messagebox.showinfo("Cleared", "Website content has been wiped!")

tk.Button(root, text="Clear Selection", command=wipe_content, fg="red").grid(row=8, column=0, columnspan=2)



root.mainloop()