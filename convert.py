def md_to_html(md_text):
    lines = md_text.split("\n")
    html = []
    in_list = False
    in_paragraph = False
    for line in lines:
        line = line.strip()
        if not line:
            if in_list:
                html.append("</ul>")
                in_list = False
            if in_paragraph:
                html.append("</p>")
                in_paragraph = False
            continue
        if line.startswith("# "):
            if in_list:
                html.append("</ul>")
                in_list = False
            if in_paragraph:
                html.append("</p>")
                in_paragraph = False
            html.append(f"<h1>{line[2:].strip()}</h1>")
        elif line.startswith("## "):
            html.append(f"<h2>{line[3:].strip()}</h2>")
        elif line.startswith("### "):
            html.append(f"<h3>{line[4:].strip()}</h3>")
        elif line.startswith("- "):
            if not in_list:
                html.append("<ul>")
                in_list = True
            item = line[2:].strip()
            item = item.replace("**", "<strong>").replace("**", "</strong>")
            html.append(f"<li>{item}</li>")
        else:
            if in_list:
                html.append("</ul>")
                in_list = False
            if not in_paragraph:
                html.append("<p>")
                in_paragraph = True
            line = line.replace("**", "<strong>").replace("**", "</strong>")
            html.append(line + " ")
    if in_list:
        html.append("</ul>")
    if in_paragraph:
        html.append("</p>")
    css = """
<style>
body { font-family: Arial, sans-serif; margin: 1in; }
h1 { font-size: 24pt; }
h2 { font-size: 18pt; }
h3 { font-size: 14pt; }
ul { list-style-type: disc; }
strong { font-weight: bold; }
</style>
"""
    return "<html><head>" + css + "</head><body>" + "\n".join(html) + "</body></html>"


with open("resume.md", "r") as f:
    md = f.read()
html = md_to_html(md)
with open("resume.html", "w") as f:
    f.write(html)
