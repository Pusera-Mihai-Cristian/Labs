def GetContent():
 file=input("Please input the file name\n")
 Content={}
 Comment={}
 Global_Comment=[]
 Current_section=""
 with open (file,"r") as f:
        for line in f:
            if len(line.strip())==0:
                continue
            elif line[0]=="#":
                Global_Comment.append(line[1:].strip())
            elif line[0]!=" ":
                Current_section=line.strip()
                Content[Current_section]=[]
                Comment[Current_section]=[]
            else:
                x=line.split("#")
                Content[Current_section].append(x[0].strip())
                if len(x)==2:
                 Comment[Current_section].append(x[1].strip())
 return Content,Comment,Global_Comment
Content,Comment,Global_Comment=GetContent()
def get_Section_list():
    ls=[]
    for x in Content.keys():
        ls.append(x)
    return ls
def get_Section_content(Section):
    return Content[Section]
def get_Section_comments(Section):
   return Comment[Section]
