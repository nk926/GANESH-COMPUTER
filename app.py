from flask import Flask, request, session, redirect, url_for, send_from_directory
import urllib.request, json, os, urllib.parse, base64, time, re
app = Flask(__name__)
app.secret_key = "ganesh-satner-secret-123"
GOOGLE_SHEET_URL = "https://script.google.com/macros/s/AKfycbxsQEeckDnW14PqQ0wyXE1fb7TRNXa_eCMu7uwfwldd9ByxRGiNWfOjwZZW2AT0rFn4/exec"
SHEET_ID = "1MX-5EKugszgAGoG-DDjyqPmXAoDirgxTY6kVMpqCsU4"
SHEET_LINK = "https://docs.google.com/spreadsheets/d/" + SHEET_ID + "/edit?usp=sharing"
PASS_FILE = "admin_pass.txt"
SETTINGS_FILE = "settings.json"
NOTES_FILE = "notes.json"
NOTES_DIR = "uploads/notes"
LOGO_FILE = "uploads/logo.jpg"
RESULT_LINK_DEFAULT = "https://mcu.ac.in"
os.makedirs("uploads", exist_ok=True)
os.makedirs(NOTES_DIR, exist_ok=True)
def clean_name(n):
    n = n.replace(" ", "_")
    return re.sub(r'[^A-Za-z0-9_.\-]', '', n)
DEFAULT_SETTINGS = {"title1":"GANESH COMPUTER","title2":"AND EDUCATION CENTER SATNER","address":"ADDRESS - AT POST SATNER, TEHSIL ATHNER, DISTRICT BETUL, MP","call":"9584222856","main_title":"Computer Seekhna Ab Aasan Hai!","sub1":"DCA | PGDCA | Tally + GST | Basic Computer","sub2":"Satner Ka No.1 Computer Center - Aaj Hi Admission Lo!","result_link":"https://mcu.ac.in","scroll_msg":"🎉 ADMISSION OPEN HAI - DCA | PGDCA | TALLY + GST - AAJ HI ADMISSION LO - CALL KARO - 9584222856 🎉","scroll_size":"26","scroll_color":"#991b1b","scroll_bg":"#fde047","scroll_font":"Arial","scroll_speed":"20","courses":{"dca":{"name":"DCA - Diploma in Computer Applications","fees":"Rs.9,500","duration":"1 Saal","bg":"#dbeafe","details":"Admission: 1000 | Enrollment: 2150 | Exam: 2150 | Teaching: 4200 | Total: 9500","syllabus":"Computer Basic, MS Word, Excel, PowerPoint, Internet, Typing, Tally Basic"},"pgdca":{"name":"PGDCA - Post Graduation Diploma","fees":"Rs.10,000","duration":"1 Saal","bg":"#dcfce7","details":"Admission: 1000 | Enrollment: 2150 | Exam: 2150 | Teaching: 4700 | Total: 10000","syllabus":"Fundamental, PC Package, MS Access, Python, Internet, Corel Draw, Typing"},"tally":{"name":"Basic Tally + GST","fees":"Rs.3,000","duration":"3 Mahina","bg":"#fef9c3","details":"Total Fees: 3000","syllabus":"Tally Prime, GST, Billing, Account, Inventory"},"daily":{"name":"Basic Computer Classes","fees":"Rs.3,000","duration":"3 Mahina","bg":"#fce7f3","details":"Per Month: 1000 | Total: 3000","syllabus":"Har Roz 2 Ghante - Computer, Typing, Office Work, Excel, Internet"}}}
def load_notes():
    try:
        if os.path.exists(NOTES_FILE): return json.load(open(NOTES_FILE,encoding="utf-8"))
    except: pass
    return []
def save_notes(l): json.dump(l, open(NOTES_FILE,"w",encoding="utf-8"), ensure_ascii=False, indent=2)
def load_settings():
    try:
        if os.path.exists(SETTINGS_FILE):
            d=json.load(open(SETTINGS_FILE,encoding="utf-8"))
            for k,v in DEFAULT_SETTINGS.items():
                if k not in d: d[k]=v
            return d
    except: pass
    return json.loads(json.dumps(DEFAULT_SETTINGS))
def save_settings(d): json.dump(d, open(SETTINGS_FILE,"w",encoding="utf-8"), ensure_ascii=False, indent=2)
def get_upi(): return load_settings().get("call","9584222856")
def set_upi(n):
    s=load_settings(); s["call"]=n.strip(); save_settings(s)
def get_pass():
    if os.path.exists(PASS_FILE): return open(PASS_FILE).read().strip()
    return "Ganesh123"
def set_pass(p): open(PASS_FILE,'w').write(p)
def get_students():
    try:
        req=urllib.request.Request(GOOGLE_SHEET_URL+"?action=getStudents",headers={'User-Agent':'Mozilla/5.0'})
        return json.loads(urllib.request.urlopen(req,timeout=10).read().decode('utf-8'))
    except: return []
def send_to_sheet(data):
    try:
        req=urllib.request.Request(GOOGLE_SHEET_URL,data=json.dumps(data).encode(),headers={'Content-Type':'application/json'})
        urllib.request.urlopen(req,timeout=10)
    except: pass
def save_admission_form(data, photo_file):
    token=str(int(time.time()*1000))
    try:
        json.dump(data, open("uploads/"+token+".json","w",encoding="utf-8"), ensure_ascii=False)
        pn=""
        if photo_file and photo_file.filename!='':
            pn=token+".jpg"; photo_file.save("uploads/"+pn)
        return token,pn
    except: return token,""
def load_admission_form(token):
    try:
        data=json.load(open("uploads/"+token+".json",encoding="utf-8")); pu=""
        if os.path.exists("uploads/"+token+".jpg"): pu="data:image/jpeg;base64,"+base64.b64encode(open("uploads/"+token+".jpg","rb").read()).decode('utf-8')
        return data,pu
    except: return {},""
def header():
    s=load_settings(); upi=s.get("call","9584222856"); rl=s.get("result_link",RESULT_LINK_DEFAULT); msg=s.get("scroll_msg",""); sz=s.get("scroll_size","26"); col=s.get("scroll_color","#991b1b"); bg=s.get("scroll_bg","#fde047"); fn=s.get("scroll_font","Arial"); sp=s.get("scroll_speed","20")
    logo_url="/logo" if os.path.exists(LOGO_FILE) else "https://i.ytimg.com/vi/qavwyyXLLWk/maxresdefault.jpg"
   h+='<meta name="viewport" content="width=device-width, initial-scale=1.0">'
    h="<style>
    @media only screen and (max-width:768px){h1{font-size:22px !important;text-align:center !important;white-space:normal !important;}header{width:100% !important;}}
    html,body{overflow-x:hidden !important;max-width:100% !important;}*{box-sizing:border-box !important;}img{max-width:100% !important;height:auto !important;}.home-menu{position:relative;display:inline-block}.home-btn{background:#fde047;color:#1e3a8a;padding:12px 26px;border-radius:20px;font-weight:900;font-size:22px;border:none;cursor:pointer}.home-drop{display:none;position:absolute;left:0;top:100%;background:white;min-width:430px;border-radius:12px;box-shadow:0 8px 20px rgba(0,0,0,0.3);z-index:100;overflow:hidden}.home-menu:hover .home-drop{display:block}.home-drop a{display:block;padding:14px 18px;color:#1e3a8a;text-decoration:none;font-weight:bold;font-size:19px;border-bottom:1px solid #eee;white-space:nowrap}.home-drop a:hover{background:#eff6ff}@keyframes scrollX{0%{transform:translateX(100%)}100%{transform:translateX(-100%)}}.scroll-box{overflow:hidden;background:"+bg+";border-top:3px solid #000;border-bottom:3px solid #000;padding:12px 0}.scroll-txt{display:inline-block;white-space:nowrap;font-size:"+sz+"px;font-weight:900;color:"+col+";font-family:"+fn+";animation:scrollX "+sp+"s linear infinite;padding-left:100%}</style>"
    h+="<div style='background:linear-gradient(90deg,#0f172a,#1e3a8a,#2563eb);color:white;padding:15px 15px 12px 15px;position:sticky;top:0;z-index:10;width:100%;box-sizing:border-box'>"
    h+="<div style='display:flex;align-items:center;gap:20px;max-width:1400px;margin:0 auto'><img src='"+logo_url+"' style='width:140px;height:140px;object-fit:cover;border-radius:12px;border:4px solid #fde047;flex-shrink:0'><div style='text-align:center;flex:1'><h1 style='margin:0;font-weight:900;font-size:88px;line-height:1.05;white-space:nowrap'>"+s.get("title1","")+"</h1><h1 style='margin:0;font-weight:900;font-size:60px;line-height:1.05;white-space:nowrap'>"+s.get("title2","")+"</h1><p style='margin:14px 0 0 0;font-size:26px;font-weight:900;color:#fde047;white-space:nowrap'>"+s.get("address","")+"</p></div></div>"
    h+="<div style='display:flex;align-items:center;justify-content:space-between;max-width:1400px;margin:12px auto 0 auto;padding:5px 0'><div class='home-menu'><button class='home-btn' onclick=\"window.location.href='/'\">HOME ▼</button><div class='home-drop'><a href='/courses'>📚 Courses Dekho</a><a href='/admission'>🟢 Admission Ke Liye Click Karo</a><a href='/fees'>🟣 Fees Jama Karo</a><a href='"+rl+"' target='_blank'>🟠 Result Ke Liye Click Karo</a><a href='/notes'>📝 Notes</a></div></div><div style='text-align:center;flex:1'><span style='font-size:18px;font-weight:bold;color:#fde047'>📞 CONTACT - </span><span style='font-size:28px;font-weight:900;color:white;white-space:nowrap'>📱 "+upi+"</span></div><a href='/admin' style='background:#fde047;color:#1e3a8a;padding:12px 26px;border-radius:20px;text-decoration:none;font-size:22px;font-weight:900'>ADMIN</a></div></div>"
    h+="<div class='scroll-box'><div class='scroll-txt'>"+msg+"</div></div>"
    return h
def slider():
    photos=["https://images.unsplash.com/photo-1522202176988-66273c2fd55f?w=1200","https://images.unsplash.com/photo-1531482615713-2afd69097998?w=1200","https://images.unsplash.com/photo-1543269865-cbf427effbad?w=1200","https://images.unsplash.com/photo-1523240795612-9a054b0db644?w=1200","https://images.unsplash.com/photo-1503676260728-1c00da094a0b?w=1200","https://images.unsplash.com/photo-1517245386807-bb43f82c33c4?w=1200"]
    jp=str(photos).replace("'","\"")
    s="<div style='padding:12px'><div style='display:flex;gap:12px'><img id='big1' src='"+photos[0]+"' style='width:50%;height:520px;object-fit:cover;border-radius:14px'><img id='big2' src='"+photos[1]+"' style='width:50%;height:520px;object-fit:cover;border-radius:14px'></div></div>"
    s+="<script>var photos2="+jp+";var j=0;function show2(){var a=document.getElementById('big1');var b=document.getElementById('big2');a.src=photos2[j%photos2.length];b.src=photos2[(j+1)%photos2.length];}function next2(){j=(j+2)%photos2.length;show2();}setInterval(next2,3000);</script>"
    return s
def attractive_title():
    s=load_settings()
    return "<div style='text-align:center;padding:18px 15px 5px 15px'><div style='display:inline-block;background:linear-gradient(90deg,#dc2626,#ea580c,#f59e0b,#22c55e,#2563eb,#7c3aed,#dc2626);padding:4px;border-radius:20px'><div style='background:white;padding:18px 28px;border-radius:16px'><h1 style='margin:0;font-size:42px;font-weight:900;color:#1e3a8a'>✨ "+s.get("main_title","")+" ✨</h1><p style='margin:8px 0 0 0;font-size:20px;font-weight:bold;color:#1e3a8a'>💻 "+s.get("sub1","")+" 💻</p><p style='margin:6px 0 0 0;font-size:18px;color:#555'>⭐ "+s.get("sub2","")+" ⭐</p></div></div><p style='font-size:18px;font-weight:bold;color:#1e3a8a;margin:10px 0 0 0'>Admission / Fees / Result Ke Liye Upar HOME Button Dabao! 👆</p></div>"
def page(body): return "<body style='margin:0;background:#f1f5f9;font-family:sans-serif'>"+header()+body+"</body>"
def paymode_select():
    upi=get_upi()
    return "<select name='paymode' style='padding:16px;width:100%;font-size:22px;font-weight:bold'><option>UPI - PhonePe / GPay / Paytm - "+upi+" Par Pay Karo</option><option>Cash - Center Par Jama Kiya</option><option>Bank Transfer</option></select>"
def eye_field(iid,name,ph):
    return "<div style='display:flex;gap:6px'><input id='"+iid+"' name='"+name+"' type='password' placeholder='"+ph+"' required style='padding:16px;width:100%;font-size:22px;flex:1'><button type='button' onclick=\"var i=document.getElementById('"+iid+"');if(i.type=='password'){i.type='text';this.innerHTML='🙈';}else{i.type='password';this.innerHTML='👁️';}\" style='background:#e5e7eb;border:1px solid #ccc;border-radius:10px;padding:12px 14px;font-size:24px'>👁️</button></div>"
def file_icon(fn):
    f=fn.lower()
    if f.endswith(".pdf"): return "📕 PDF"
    if f.endswith((".mp4",".mov",".mkv",".webm")): return "🎥 Video"
    if f.endswith((".jpg",".jpeg",".png",".webp",".gif")): return "🖼️ Photo"
    if f.endswith((".doc",".docx")): return "📄 Word"
    if f.endswith((".xls",".xlsx")): return "📊 Excel"
    if f.endswith((".ppt",".pptx")): return "📽️ PPT"
    if f.endswith((".html",".htm")): return "🌐 Web Design"
    if f.endswith(".txt"): return "📝 Text"
    return "📝 File"
@app.route('/logo')
def logo():
    if os.path.exists(LOGO_FILE): return send_from_directory(os.path.abspath("uploads"),"logo.jpg")
    return redirect("https://i.ytimg.com/vi/qavwyyXLLWk/maxresdefault.jpg")
@app.route('/')
def home(): return page(slider()+attractive_title())
@app.route('/notes')
def notes_page():
    s=load_settings(); notes=load_notes()
    b="<div style='padding:20px'><a href='/' style='font-size:22px;font-weight:bold;text-decoration:none'>← Home Wapas Jao</a><h2 style='font-size:34px'>📝 Notes - Free Mein Padho</h2>"
    if not notes: b+="<div style='background:white;padding:25px;border-radius:15px;text-align:center'><p style='font-size:24px'>Abhi Notes Upload Nahi Hue Hain!</p></div>"
    for idx,n in enumerate(notes):
        b+="<div style='background:white;padding:25px;border-radius:18px;margin-bottom:15px;border-left:8px solid #7c3aed'><h3 style='margin:0;color:#1e3a8a;font-size:28px'>"+file_icon(n['file'])+" "+n['title']+"</h3><div style='margin-top:15px;display:flex;gap:12px;flex-wrap:wrap'><a href='/view/"+str(idx)+"' style='background:#1e3a8a;color:white;padding:14px 28px;border-radius:12px;text-decoration:none;font-weight:bold;font-size:22px'>👁️ Direct Kholo</a><a href='/file/"+str(idx)+"' download style='background:#22c55e;color:white;padding:14px 28px;border-radius:12px;text-decoration:none;font-weight:bold;font-size:22px'>⬇️ Download Karo</a></div></div>"
    b+="</div>"; return page(b)
@app.route('/view/<int:nid>')
def view_note(nid):
    notes=load_notes()
    if nid<0 or nid>=len(notes): return "Notes Nahi Mila"
    n=notes[nid]; fn=n['file'].lower()
    b="<div style='padding:20px;max-width:1000px;margin:0 auto;text-align:center'><a href='/notes' style='font-size:22px;font-weight:bold'>← Notes Mein Wapas Jao</a><h2 style='font-size:30px'>📝 "+n['title']+"</h2>"
    if fn.endswith((".jpg",".jpeg",".png",".webp",".gif")): b+="<img src='/file/"+str(nid)+"' style='width:100%;max-width:850px;border-radius:15px;border:3px solid #7c3aed'>"
    elif fn.endswith(".pdf"): b+="<iframe src='/file/"+str(nid)+"' style='width:100%;height:700px;border:2px solid #1e3a8a;border-radius:12px'></iframe><p style='font-size:20px'>📕 PDF Yahi Pe Khul Gayi Hai!</p>"
    elif fn.endswith((".mp4",".mov",".webm")): b+="<video src='/file/"+str(nid)+"' controls style='width:100%;max-width:850px'></video>"
    elif fn.endswith((".html",".htm")): b+="<iframe src='/file/"+str(nid)+"' style='width:100%;height:700px;border:2px solid #1e3a8a;border-radius:12px;background:white'></iframe><p style='font-size:20px;color:#1e3a8a;font-weight:bold'>🌐 Web Design Wali File - Jaisi Banai Thi Waisi Hi Khul Gayi!</p>"
    elif fn.endswith(".txt"):
        try: txt=open(os.path.join(NOTES_DIR,n['file']),encoding="utf-8",errors="ignore").read()
        except: txt=""
        b+="<div style='background:white;padding:30px;border-radius:15px;text-align:left'><pre style='font-size:22px;white-space:pre-wrap'>"+txt+"</pre></div>"
    elif fn.endswith((".doc",".docx",".xls",".xlsx",".ppt",".pptx")):
        full_url=request.host_url+"file/"+str(nid)
        gview="https://docs.google.com/gview?embedded=1&url="+urllib.parse.quote(full_url,safe='')
        b+="<iframe src='"+gview+"' style='width:100%;height:700px;border:2px solid #1e3a8a;border-radius:12px'></iframe><p style='font-size:20px;color:#1e3a8a;font-weight:bold'>📄 Word / Excel / PPT - Jaisa Hai Waisa Hi Khulega - Wahi Font - Wahi Design!</p>"
    else: b+="<p style='font-size:24px'>File Dekhne Ke Liye Neeche Download Dabao</p>"
    b+="<br><br><div style='display:flex;gap:12px;justify-content:center;flex-wrap:wrap'><a href='/file/"+str(nid)+"' download style='background:#22c55e;color:white;padding:16px 35px;border-radius:12px;text-decoration:none;font-weight:bold;font-size:24px'>⬇️ Download Karo</a></div></div>"
    return page(b)
@app.route('/file/<int:nid>')
def file_note(nid):
    notes=load_notes()
    if nid<0 or nid>=len(notes): return "File Nahi Mili"
    fn=notes[nid]['file']; full=os.path.join(NOTES_DIR,fn)
    if not os.path.exists(full): return page("<div style='padding:40px;text-align:center'><h1 style='color:red'>File Nahi Mili!</h1><a href='/notes'>Wapas Jao</a></div>")
    return send_from_directory(os.path.abspath(NOTES_DIR),fn)
@app.route('/open/<int:nid>')
def open_note(nid): return redirect(url_for('view_note',nid=nid))
@app.route('/admin/message', methods=['GET','POST'])
def admin_message():
    if not session.get('admin'): return redirect(url_for('admin'))
    s=load_settings()
    if request.method=='POST':
        s["scroll_msg"]=request.form.get('msg','').strip()
        s["scroll_size"]=request.form.get('size','26')
        s["scroll_color"]=request.form.get('color','#991b1b')
        s["scroll_bg"]=request.form.get('bg','#fde047')
        s["scroll_font"]=request.form.get('font','Arial')
        s["scroll_speed"]=request.form.get('speed','20')
        save_settings(s)
        return page("<div style='padding:40px;text-align:center'><h1 style='color:green'>Message Save Ho Gaya!</h1><p style='font-size:24px'>"+s["scroll_msg"]+"</p><a href='/'>Home Pe Dekho - Chalti Patti Mein Dikhenga</a> | <a href='/admin'>Admin Mein Jao</a></div>")
    msg=s.get("scroll_msg",""); sz=s.get("scroll_size","26"); col=s.get("scroll_color","#991b1b"); bg=s.get("scroll_bg","#fde047"); fn2=s.get("scroll_font","Arial"); sp=s.get("scroll_speed","20")
    b="<div style='padding:20px;max-width:800px;margin:0 auto'><h1>📢 Message Likho - Chalti Patti Ke Liye</h1>"
    b+="<div style='background:"+bg+";padding:12px;border-radius:10px;overflow:hidden;white-space:nowrap'><marquee style='font-size:"+sz+"px;color:"+col+";font-family:"+fn2+";font-weight:900'>"+msg+"</marquee></div><p style='color:#555;font-size:20px'>Upar Preview Hai - Neeche Se Style Badlo - Live Dikhenga!</p>"
    b+="<form method='POST' id='mf' style='background:white;padding:25px;border-radius:15px;display:flex;flex-direction:column;gap:14px'>"
    b+="<label style='font-size:22px;font-weight:bold'>😀 Emoji Dabao - Message Mein Add Ho Jayega</label><div style='display:flex;flex-wrap:wrap;gap:8px'>"
    for e in ["🎉","🔥","⭐","📢","💻","📚","✅","❤️","🙏","🎓","💰","📝","👉","✨","🏆"]:
        b+="<button type='button' onclick=\"document.getElementById('msgbox').value+='"+e+"';\" style='font-size:30px;background:#f1f5f9;border:1px solid #ccc;border-radius:10px;padding:8px 12px;cursor:pointer'>"+e+"</button>"
    b+="</div>"
    b+="<label style='font-size:22px;font-weight:bold'>Message Type Karo</label><textarea id='msgbox' name='msg' rows='3' required style='padding:14px;font-size:22px'>"+msg+"</textarea>"
    b+="<label style='font-size:22px;font-weight:bold'>✍️ Font Size - Kitna Bada Chahiye?</label><select name='size' style='padding:14px;font-size:22px'><option value='18' "+("selected" if sz=="18" else "")+">Chhota - 18</option><option value='22' "+("selected" if sz=="22" else "")+">Medium - 22</option><option value='26' "+("selected" if sz=="26" else "")+">Bada - 26</option><option value='32' "+("selected" if sz=="32" else "")+">Bahut Bada - 32</option><option value='40' "+("selected" if sz=="40" else "")+">Sabse Bada - 40</option></select>"
    b+="<label style='font-size:22px;font-weight:bold'>🎨 Font Ka Rang - Kaun Sa Colour?</label><input type='color' name='color' value='"+col+"' style='height:50px;width:100%'><div style='display:flex;gap:8px;flex-wrap:wrap'><button type='button' onclick=\"document.querySelector('input[name=color]').value='#991b1b'\" style='background:#991b1b;color:white;padding:10px 16px;border:none;border-radius:8px;font-size:18px'>Laal</button><button type='button' onclick=\"document.querySelector('input[name=color]').value='#1e3a8a'\" style='background:#1e3a8a;color:white;padding:10px 16px;border:none;border-radius:8px;font-size:18px'>Neela</button><button type='button' onclick=\"document.querySelector('input[name=color]').value='#047857'\" style='background:#047857;color:white;padding:10px 16px;border:none;border-radius:8px;font-size:18px'>Hara</button><button type='button' onclick=\"document.querySelector('input[name=color]').value='#000000'\" style='background:#000;color:white;padding:10px 16px;border:none;border-radius:8px;font-size:18px'>Kaala</button><button type='button' onclick=\"document.querySelector('input[name=color]').value='#ffffff'\" style='background:#fff;padding:10px 16px;border-radius:8px;font-size:18px'>Safed</button></div>"
    b+="<label style='font-size:22px;font-weight:bold'>🖌️ Patti Ka Rang - Background Colour</label><input type='color' name='bg' value='"+bg+"' style='height:50px;width:100%'><div style='display:flex;gap:8px;flex-wrap:wrap'><button type='button' onclick=\"document.querySelector('input[name=bg]').value='#fde047'\" style='background:#fde047;padding:10px 16px;border:none;border-radius:8px;font-size:18px'>Peela</button><button type='button' onclick=\"document.querySelector('input[name=bg]').value='#22c55e'\" style='background:#22c55e;color:white;padding:10px 16px;border:none;border-radius:8px;font-size:18px'>Hara</button><button type='button' onclick=\"document.querySelector('input[name=bg]').value='#38bdf8'\" style='background:#38bdf8;padding:10px 16px;border:none;border-radius:8px;font-size:18px'>Aasmani</button><button type='button' onclick=\"document.querySelector('input[name=bg]').value='#f472b6'\" style='background:#f472b6;padding:10px 16px;border:none;border-radius:8px;font-size:18px'>Gulabi</button><button type='button' onclick=\"document.querySelector('input[name=bg]').value='#ffffff'\" style='background:#fff;padding:10px 16px;border-radius:8px;font-size:18px'>Safed</button></div>"
    b+="<label style='font-size:22px;font-weight:bold'>🔤 Font Design - Kaun Sa Style?</label><select name='font' style='padding:14px;font-size:22px'><option value='Arial' "+("selected" if fn2=="Arial" else "")+">Normal - Arial</option><option value='Verdana' "+("selected" if fn2=="Verdana" else "")+">Saaf - Verdana</option><option value='Georgia' "+("selected" if fn2=="Georgia" else "")+">Stylish - Georgia</option><option value='Courier New' "+("selected" if fn2=="Courier New" else "")+">Typewriter - Courier</option><option value='Impact' "+("selected" if fn2=="Impact" else "")+">Mota - Impact</option></select>"
    b+="<label style='font-size:22px;font-weight:bold'>⚡ Chalti Patti Ki Speed</label><select name='speed' style='padding:14px;font-size:22px'><option value='30' "+("selected" if sp=="30" else "")+">Dheere - Slow</option><option value='20' "+("selected" if sp=="20" else "")+">Normal</option><option value='10' "+("selected" if sp=="10" else "")+">Tez - Fast</option><option value='6' "+("selected" if sp=="6" else "")+">Bahut Tez</option></select>"
    b+="<button style='background:#dc2626;color:white;padding:16px;border:none;border-radius:12px;font-weight:bold;font-size:24px'>✅ Save Karo - Patti Mein Chalega</button></form><br><a href='/admin' style='font-size:22px'>Admin Mein Wapas Jao</a></div>"
    return page(b)
@app.route('/admin/notes', methods=['GET','POST'])
def admin_notes():
    if not session.get('admin'): return redirect(url_for('admin'))
    if request.method=='POST':
        title=request.form.get('title','').strip(); f=request.files.get('file')
        if title and f and f.filename!='':
            fn=str(int(time.time()*1000))+"_"+clean_name(f.filename); f.save(os.path.join(NOTES_DIR,fn))
            lst=load_notes(); lst.append({"title":title,"file":fn}); save_notes(lst)
            return page("<div style='padding:40px;text-align:center'><h1 style='color:green'>Upload Ho Gaya!</h1><p style='font-size:24px'>"+title+"</p><a href='/notes'>Notes Mein Dekho</a></div>")
        return page("<div style='padding:40px;text-align:center'><h1 style='color:red'>Naam Aur File Dono Chahiye!</h1><a href='/admin/notes'>Dobara Karo</a></div>")
    notes=load_notes()
    b="<div style='padding:20px;max-width:800px;margin:0 auto'><h1>📝 Upload All</h1><form method='POST' enctype='multipart/form-data' style='background:white;padding:25px;border-radius:15px;display:flex;flex-direction:column;gap:14px'><label style='font-size:22px;font-weight:bold'>Naam Likho</label><input name='title' required placeholder='Jaise DCA Notes' style='padding:16px;font-size:22px'><label style='font-size:22px;font-weight:bold'>File Chuno</label><input name='file' type='file' required style='padding:14px;background:#eff6ff;font-size:20px'><button style='background:#7c3aed;color:white;padding:16px;border:none;border-radius:12px;font-weight:bold;font-size:24px'>📤 Upload Karo</button></form><h2>Total: "+str(len(notes))+"</h2>"
    for idx,n in enumerate(notes):
        ex="✅" if os.path.exists(os.path.join(NOTES_DIR,n['file'])) else "❌ File Nahi Hai"
        b+="<div style='background:white;padding:15px;border-radius:12px;margin-bottom:10px;display:flex;justify-content:space-between'><b style='font-size:20px'>"+file_icon(n['file'])+" "+n['title']+"<br><span style='font-size:16px'>"+ex+"</span></b><span><a href='/view/"+str(idx)+"' style='background:#22c55e;color:white;padding:10px 18px;border-radius:8px;text-decoration:none;font-size:18px'>Dekho</a> <a href='/admin/notes-delete?file="+urllib.parse.quote(n['file'])+"' onclick=\"return confirm('Pakka Delete?')\" style='background:#dc2626;color:white;padding:10px 18px;border-radius:8px;text-decoration:none;font-size:18px'>Delete</a></span></div>"
    b+="<br><a href='/admin' style='font-size:22px'>Admin Mein Wapas Jao</a></div>"; return page(b)
@app.route('/admin/notes-delete')
def admin_notes_delete():
    if not session.get('admin'): return redirect(url_for('admin'))
    fn=request.args.get('file',''); lst=[x for x in load_notes() if x['file']!=fn]; save_notes(lst)
    try:
        if os.path.exists(os.path.join(NOTES_DIR,fn)): os.remove(os.path.join(NOTES_DIR,fn))
    except: pass
    return redirect(url_for('admin_notes'))
@app.route('/courses')
def courses_page():
    s=load_settings(); C=s.get("courses",{})
    b="<div style='padding:20px'><a href='/' style='font-size:22px;font-weight:bold'>← Home</a><h2 style='font-size:32px'>Hamare Courses:</h2>"
    for k,c in C.items():
        b+="<div style='background:"+c['bg']+";padding:28px;border-radius:18px;margin-bottom:18px'><h3 style='color:#1e3a8a;font-size:30px;margin:0'>"+c['name']+"</h3><p style='font-size:24px;font-weight:bold;margin:10px 0'>"+c['duration']+" | Fees: "+c['fees']+"</p><a href='/course/"+k+"' style='display:inline-block;background:#1e3a8a;color:white;padding:14px 28px;border-radius:12px;text-decoration:none;font-weight:bold;font-size:22px;margin-top:8px'>👉 Sampurn Jankari Ke Liye Click Karo</a></div>"
    return page(b+"</div>")
@app.route('/course/<name>')
def course(name):
    s=load_settings(); c=s.get("courses",{}).get(name)
    if not c: return "Course Nahi Mila"
    b="<div style='padding:25px'><a href='/courses' style='font-size:22px;font-weight:bold'>Back</a><h1 style='color:#1e3a8a;font-size:44px'>"+c['name']+"</h1><div style='background:white;padding:30px;border-radius:18px;font-size:28px;line-height:1.9'><p><b>Duration:</b> "+c['duration']+"</p><div style='background:#eff6ff;padding:20px;font-size:26px'>"+c['details']+"</div><p><b>Kya Sikhenge:</b><br>"+c['syllabus']+"</p><a href='/admission' style='display:block;text-align:center;background:#22c55e;color:white;padding:20px;border-radius:14px;text-decoration:none;font-weight:bold;font-size:26px'>Admission Ke Liye Click Karo</a></div></div>"
    return page(b)
@app.route('/admission', methods=['GET','POST'])
def admission():
    if request.method=='POST':
        token=request.form.get('token','')
        if session.get('last_token')==token and token!='': return redirect(url_for('success',id=token))
        session['last_token']=token; data={k:request.form.get(k,'') for k in ['name','father','mother','dob','mobile','course','address','paymode','txn']}
        nt,pn=save_admission_form(data, request.files.get('photo')); data['type']='ADMISSION'; send_to_sheet(data); return redirect(url_for('success',id=nt))
    s=load_settings(); C=s.get("courses",{}); token=str(int(time.time()*1000)); opts="".join(["<option>"+c['name']+" - "+c['fees']+"</option>" for c in C.values()])
    b="<div style='padding:20px'><h2 style='font-size:34px'>Admission Form</h2><form method='POST' enctype='multipart/form-data' autocomplete='off' style='background:white;padding:25px;border-radius:15px;display:flex;flex-direction:column;gap:16px'><input type='hidden' name='token' value='"+token+"'><label style='font-size:24px;font-weight:bold'>Student Photo *</label><input name='photo' type='file' accept='image/*' required style='padding:16px;background:#eff6ff;font-size:20px'><label style='font-size:24px;font-weight:bold'>Student Name *</label><input name='name' required style='padding:16px;font-size:24px'><label style='font-size:24px;font-weight:bold'>Father Name *</label><input name='father' required style='padding:16px;font-size:24px'><label style='font-size:24px;font-weight:bold'>Mother Name *</label><input name='mother' required style='padding:16px;font-size:24px'><label style='font-size:24px;font-weight:bold'>Date of Birth</label><input name='dob' type='date' style='padding:16px;font-size:22px'><label style='font-size:24px;font-weight:bold'>Mobile *</label><input name='mobile' required style='padding:16px;font-size:24px'><label style='font-size:24px;font-weight:bold'>Course</label><select name='course' style='padding:16px;font-size:22px'>"+opts+"</select><label style='font-size:24px;font-weight:bold'>Address *</label><input name='address' required style='padding:16px;font-size:24px'><label style='font-size:24px;font-weight:bold'>Fees Kaise Di?</label>"+paymode_select()+"<label style='font-size:24px;font-weight:bold'>Transaction ID / UTR *</label><input name='txn' placeholder='UPI Ho To UTR - Cash Ho To CASH Likho' required style='padding:16px;font-size:22px'><button style='background:#22c55e;color:white;padding:18px;border:none;border-radius:12px;font-weight:bold;font-size:26px'>Form Jama Karo</button></form></div>"
    return page(b)
@app.route('/fees', methods=['GET','POST'])
def fees():
    if request.method=='POST':
        nm=request.form.get('name','').strip(); mb=request.form.get('mobile','').strip()
        token=request.form.get('token','')
        if session.get('last_fees_token')==token and token!='': return redirect(url_for('fees_success',name=nm,amount=request.form.get('amount',''),fees_type=request.form.get('fees_type','')))
        students=get_students()
        found=False
        for s in students:
            if str(s.get('name','')).strip().lower()==nm.lower() and str(s.get('mobile','')).strip()==mb:
                found=True; break
        if not found:
            return page("<div style='padding:30px;text-align:center'><div style='background:white;padding:35px;border-radius:20px'><h1 style='color:#dc2626'>⚠️ Aapka Admission Nahi Hai!</h1><p style='font-size:26px'>Naam: <b>"+nm+"</b><br>Mobile: <b>"+mb+"</b></p><p style='font-size:22px;color:#555'>Aapka Naam Admission List Mein Nahi Hai - Isliye Fees Jama Nahi Hogi!</p><p style='font-size:22px'>Pehle Admission Lo - Fir Fees Jama Karo!</p><a href='/admission' style='background:#22c55e;color:white;padding:16px 35px;border-radius:12px;text-decoration:none;font-weight:bold;font-size:22px'>👉 Admission Ke Liye Click Karo</a><br><br><a href='/fees' style='font-size:22px'>Wapas Jao - Naam / Mobile Dobara Check Karo</a></div></div>")
        session['last_fees_token']=token; data={'type':'FEES','name':nm,'mobile':mb,'fees_type':request.form.get('fees_type',''),'amount':request.form.get('amount',''),'paymode':request.form.get('paymode',''),'txn':request.form.get('txn','')}; send_to_sheet(data); return redirect(url_for('fees_success',name=data['name'],amount=data['amount'],fees_type=data['fees_type']))
    token=str(int(time.time()*1000))
    b="<div style='padding:20px'><h2 style='font-size:34px'>Fees Jama Karo</h2><form method='POST' autocomplete='off' style='background:white;padding:25px;border-radius:15px;display:flex;flex-direction:column;gap:16px'><input type='hidden' name='token' value='"+token+"'><label style='font-size:24px;font-weight:bold'>Apna Naam Likho *</label><input name='name' placeholder='Jaise - Mohan Kumar' required style='padding:16px;font-size:24px'><label style='font-size:24px;font-weight:bold'>Apna Mobile *</label><input name='mobile' placeholder='Apna Mobile Number Likho' required style='padding:16px;font-size:24px'><label style='font-size:24px;font-weight:bold'>Kaun Si Fees?</label><select name='fees_type' style='padding:16px;font-size:22px'><option>Admission Fees</option><option>Enrollment Fees - 2150</option><option>Exam Fees - 2150</option><option>Teaching Fees</option><option>Monthly Fees - 1000</option></select><label style='font-size:24px;font-weight:bold'>Kitni Fees?</label><input name='amount' type='number' required style='padding:16px;font-size:24px'><label style='font-size:24px;font-weight:bold'>Fees Kaise Di?</label>"+paymode_select()+"<label style='font-size:24px;font-weight:bold'>UTR *</label><input name='txn' placeholder='UPI Ho To UTR - Cash Ho To CASH Likho' required style='padding:16px;font-size:22px'><button style='background:#7c3aed;color:white;padding:18px;border:none;border-radius:12px;font-weight:bold;font-size:26px'>Fees Jama Karo</button></form></div>"
    return page(b)
@app.route('/admin/fees', methods=['GET','POST'])
def admin_fees():
    if not session.get('admin'): return redirect(url_for('admin'))
    students=get_students()
    if request.method=='POST':
        token=request.form.get('token','')
        if session.get('last_fees_token')==token and token!='': return redirect(url_for('fees_success',name=request.form.get('name',''),amount=request.form.get('amount',''),fees_type=request.form.get('fees_type','')))
        session['last_fees_token']=token; data={'type':'FEES','name':request.form.get('name',''),'mobile':request.form.get('mobile',''),'fees_type':request.form.get('fees_type',''),'amount':request.form.get('amount',''),'paymode':request.form.get('paymode',''),'txn':request.form.get('txn','')}; send_to_sheet(data); return redirect(url_for('fees_success',name=data['name'],amount=data['amount'],fees_type=data['fees_type']))
    token=str(int(time.time()*1000)); opts="".join(["<option value='"+s.get('name','')+"|"+str(s.get('mobile',''))+"'>"+s.get('name','')+" - "+str(s.get('mobile',''))+" - Baaki: "+str(s.get('baaki',0))+"</option>" for s in students])
    b="<div style='padding:20px'><h2 style='font-size:34px'>Fees Jama Karo - Admin</h2><form method='POST' autocomplete='off' style='background:white;padding:25px;border-radius:15px;display:flex;flex-direction:column;gap:16px'><input type='hidden' name='token' value='"+token+"'><label style='font-size:24px;font-weight:bold'>Student Naam Chuno *</label><select name='name' onchange=\"var m=this.value.split('|');document.getElementById('mob').value=m[1]||'';\" style='padding:16px;font-size:22px'><option value=''>-- Naam Chuno --</option>"+opts+"</select><label style='font-size:24px;font-weight:bold'>Mobile *</label><input id='mob' name='mobile' required style='padding:16px;font-size:24px'><label style='font-size:24px;font-weight:bold'>Kaun Si Fees?</label><select name='fees_type' style='padding:16px;font-size:22px'><option>Admission Fees</option><option>Enrollment Fees - 2150</option><option>Exam Fees - 2150</option><option>Teaching Fees</option><option>Monthly Fees - 1000</option></select><label style='font-size:24px;font-weight:bold'>Kitni Fees?</label><input name='amount' type='number' required style='padding:16px;font-size:24px'><label style='font-size:24px;font-weight:bold'>Fees Kaise Di?</label>"+paymode_select()+"<label style='font-size:24px;font-weight:bold'>UTR *</label><input name='txn' placeholder='UPI Ho To UTR - Cash Ho To CASH Likho' required style='padding:16px;font-size:22px'><button style='background:#7c3aed;color:white;padding:18px;border:none;border-radius:12px;font-weight:bold;font-size:26px'>Fees Jama Karo</button></form><br><a href='/admin' style='font-size:22px'>Admin Mein Wapas Jao</a></div>"
    return page(b)
@app.route('/fees-success')
def fees_success(): return page("<div style='padding:30px;text-align:center'><div style='background:white;padding:35px;border-radius:20px'><h1 style='color:green'>Dear Student, Fees Jama Ho Gayi!</h1><p style='font-size:24px'>"+request.args.get('name','')+" - "+request.args.get('fees_type','')+" - Rs."+request.args.get('amount','')+"</p><a href='/' style='font-size:22px'>Home Jao</a></div></div>")
@app.route('/cancel', methods=['GET','POST'])
def cancel():
    if not session.get('admin'): return redirect(url_for('admin'))
    students=get_students()
    if request.method=='POST': return redirect(url_for('cancel_confirm',name=request.form.get('name',''),mobile=request.form.get('mobile','')))
    opts="".join(["<option value='"+s.get('name','')+"|"+str(s.get('mobile',''))+"'>"+s.get('name','')+" - "+str(s.get('mobile',''))+"</option>" for s in students])
    b="<div style='padding:20px'><h2 style='font-size:32px'>Admission Cancel Karo - Sirf Admin</h2><form method='POST' style='background:white;padding:25px;border-radius:15px;display:flex;flex-direction:column;gap:16px'><label style='font-size:24px;font-weight:bold'>Kiska Cancel Karna Hai?</label><select name='name' onchange=\"var m=this.value.split('|');document.getElementById('mob2').value=m[1]||'';\" style='padding:16px;font-size:22px'><option>-- Naam Chuno --</option>"+opts+"</select><label style='font-size:24px;font-weight:bold'>Mobile *</label><input id='mob2' name='mobile' required style='padding:16px;font-size:24px'><button style='background:#dc2626;color:white;padding:18px;border:none;border-radius:12px;font-weight:bold;font-size:24px'>Cancel Ke Liye Aage Badho</button></form></div>"
    return page(b)
@app.route('/cancel-confirm')
def cancel_confirm():
    if not session.get('admin'): return redirect(url_for('admin'))
    name=request.args.get('name',''); mobile=request.args.get('mobile','')
    return page("<div style='padding:30px;text-align:center'><div style='background:white;padding:35px;border-radius:20px'><h1 style='color:#dc2626'>Pakka Cancel Karna Hai?</h1><p style='font-size:28px'><b>"+name+"</b><br>Mobile: "+mobile+"</p><a href='/delete?name="+urllib.parse.quote(name)+"&mobile="+urllib.parse.quote(mobile)+"' style='background:#dc2626;color:white;padding:16px 35px;border-radius:12px;text-decoration:none;font-weight:bold;font-size:22px'>Haan - Pakka Delete Karo</a><br><br><a href='/admin' style='font-size:22px'>Nahi - Wapas Jao</a></div></div>")
@app.route('/delete')
def delete_student():
    if not session.get('admin'): return redirect(url_for('admin'))
    send_to_sheet({'type':'DELETE','name':request.args.get('name',''),'mobile':request.args.get('mobile','')})
    return page("<div style='padding:30px;text-align:center'><h1 style='color:green'>Admission Cancel Ho Gaya!</h1><a href='/admin' style='font-size:22px'>Admin Mein Dekho</a></div>")
@app.route('/admin/settings', methods=['GET','POST'])
def admin_settings():
    if not session.get('admin'): return redirect(url_for('admin'))
    s=load_settings()
    if request.method=='POST':
        for k in ["title1","title2","address","call","main_title","sub1","sub2","result_link"]: s[k]=request.form.get(k,s[k])
        for key in s["courses"]:
            for f in ["name","fees","duration","details","syllabus"]: s["courses"][key][f]=request.form.get(key+"_"+f,s["courses"][key][f])
        lf=request.files.get('logo')
        if lf and lf.filename!='': lf.save(LOGO_FILE)
        save_settings(s); return page("<div style='padding:40px;text-align:center'><h1 style='color:green'>Sab Save Ho Gaya!</h1><p style='font-size:22px'>Photo Bhi Badal Gayi Hai - Home Pe Dekho!</p><a href='/'>Home Dekho</a> | <a href='/admin'>Admin Mein Jao</a></div>")
    logo_show="/logo" if os.path.exists(LOGO_FILE) else "https://i.ytimg.com/vi/qavwyyXLLWk/maxresdefault.jpg"
    b="<div style='padding:20px;max-width:800px;margin:0 auto'><h1>⚙️ Setting</h1><form method='POST' enctype='multipart/form-data' style='background:white;padding:25px;border-radius:15px;display:flex;flex-direction:column;gap:14px'>"
    b+="<div style='background:#fef3c7;padding:15px;border-radius:12px;text-align:center'><h2 style='margin:0'>🙏 Ganesh Ji Ki Photo Badlo</h2><img src='"+logo_show+"' style='width:140px;height:140px;object-fit:cover;border-radius:12px;border:4px solid #f59e0b;margin:10px 0'><br><label style='font-weight:bold;font-size:20px'>Nayi Photo Chuno - Ganesh Ji Ki Ya Apni Logo Wali</label><input name='logo' type='file' accept='image/*' style='padding:14px;background:white;width:100%;box-sizing:border-box;font-size:18px'><p style='margin:5px 0 0 0;font-size:16px;color:#555'>Photo Nahi Chunoge To Purani Wali Hi Rahegi!</p></div>"
    b+="<label style='font-size:22px;font-weight:bold'>Line 1</label><input name='title1' value='"+s.get("title1","")+"' style='padding:16px;font-size:22px'><label style='font-size:22px;font-weight:bold'>Line 2</label><input name='title2' value='"+s.get("title2","")+"' style='padding:16px;font-size:22px'><label style='font-size:22px;font-weight:bold'>Address</label><input name='address' value='"+s.get("address","")+"' style='padding:16px;font-size:22px'><label style='font-size:22px;font-weight:bold'>Call / UPI - 📞 CONTACT Wala Number</label><input name='call' value='"+s.get("call","")+"' style='padding:16px;font-size:22px'><label style='font-size:22px;font-weight:bold'>Result Link</label><input name='result_link' value='"+s.get("result_link","")+"' style='padding:16px;font-size:22px'><label style='font-size:22px;font-weight:bold'>Main Title</label><input name='main_title' value='"+s.get("main_title","")+"' style='padding:16px;font-size:22px'><label style='font-size:22px;font-weight:bold'>Sub 1</label><input name='sub1' value='"+s.get("sub1","")+"' style='padding:16px;font-size:22px'><label style='font-size:22px;font-weight:bold'>Sub 2</label><input name='sub2' value='"+s.get("sub2","")+"' style='padding:16px;font-size:22px'>"
    for key,c in s.get("courses",{}).items():
        b+="<h2>📚 "+key.upper()+"</h2><label style='font-size:22px;font-weight:bold'>Naam</label><input name='"+key+"_name' value='"+c['name']+"' style='padding:16px;font-size:22px'><label style='font-size:22px;font-weight:bold'>Fees</label><input name='"+key+"_fees' value='"+c['fees']+"' style='padding:16px;font-size:22px'><label style='font-size:22px;font-weight:bold'>Duration</label><input name='"+key+"_duration' value='"+c['duration']+"' style='padding:16px;font-size:22px'><label style='font-size:22px;font-weight:bold'>Details</label><input name='"+key+"_details' value='"+c['details']+"' style='padding:16px;font-size:22px'><label style='font-size:22px;font-weight:bold'>Syllabus</label><input name='"+key+"_syllabus' value='"+c['syllabus']+"' style='padding:16px;font-size:22px'>"
    b+="<button style='background:#22c55e;color:white;padding:18px;border:none;border-radius:12px;font-weight:bold;font-size:24px'>✅ Save Karo</button></form></div>"; return page(b)
@app.route('/admin', methods=['GET','POST'])
def admin():
    if request.method=='POST':
        if request.form.get('password')==get_pass(): session['admin']=True
        else: return page("<div style='padding:40px;text-align:center'><h1 style='color:red'>Galat Password!</h1><a href='/admin'>Dobara Karo</a></div>")
    if not session.get('admin'): return page("<div style='padding:40px;max-width:500px;margin:0 auto'><div style='background:white;padding:30px;border-radius:18px;text-align:center'><h1>Admin Login</h1><form method='POST'>"+eye_field('pass1','password','Password Dalo')+"<br><br><button style='background:#1e3a8a;color:white;padding:14px 30px;border:none;border-radius:12px;font-weight:bold;font-size:22px'>Login Karo</button></form><br><a href='/admin/edit' style='font-size:20px'>Password Bhool Gaye? Edit Karo</a></div></div>")
    students=get_students(); rows=""
    for i,s in enumerate(students):
        rows+="<tr><td style='padding:10px;border:1px solid #ccc'>"+str(i+1)+"</td><td style='padding:10px;border:1px solid #ccc;font-weight:bold'>"+s.get('name','')+"</td><td style='padding:10px;border:1px solid #ccc'>"+s.get('father','')+"</td><td style='padding:10px;border:1px solid #ccc'>"+s.get('mother','')+"</td><td style='padding:10px;border:1px solid #ccc'>"+str(s.get('mobile',''))+"</td><td style='padding:10px;border:1px solid #ccc'>"+s.get('course','')+"</td><td style='padding:10px;border:1px solid #ccc'>"+s.get('address','')+"</td><td style='padding:10px;border:1px solid #ccc'>Jama:"+str(s.get('totalJama',0))+" | Baaki:"+str(s.get('baaki',0))+"</td><td style='padding:10px;border:1px solid #ccc'><a href='/admin/fees' style='background:#7c3aed;color:white;padding:8px;border-radius:8px;text-decoration:none'>Fees Lo</a> <a href='/cancel-confirm?name="+urllib.parse.quote(s.get('name',''))+"&mobile="+urllib.parse.quote(str(s.get('mobile','')))+"' style='background:#dc2626;color:white;padding:8px;border-radius:8px;text-decoration:none'>Delete</a></td></tr>"
    b="<div style='padding:20px'><h1>Ganesh Admin</h1><p style='font-size:20px'>UPI: "+get_upi()+"</p><a href='/admin/logout' style='background:#dc2626;color:white;padding:10px 20px;border-radius:10px;text-decoration:none'>Logout</a> <a href='/admin/edit' style='background:#f59e0b;color:white;padding:10px 20px;border-radius:10px;text-decoration:none'>Password Edit</a> <a href='/admin/upi' style='background:#0ea5e9;color:white;padding:10px 20px;border-radius:10px;text-decoration:none'>UPI Edit</a> <a href='"+SHEET_LINK+"' target='_blank' style='background:#22c55e;color:white;padding:10px 20px;border-radius:10px;text-decoration:none'>Sheet</a> <a href='/admin/fees' style='background:#7c3aed;color:white;padding:10px 20px;border-radius:10px;text-decoration:none'>Fees</a> <a href='/cancel' style='background:#dc2626;color:white;padding:10px 20px;border-radius:10px;text-decoration:none'>Cancel</a> <a href='/admin/settings' style='background:#7c3aed;color:white;padding:10px 20px;border-radius:10px;text-decoration:none'>⚙️ Setting</a> <a href='/admin/notes' style='background:#ec4899;color:white;padding:10px 20px;border-radius:10px;text-decoration:none'>📝 Upload All</a> <a href='/admin/message' style='background:#dc2626;color:white;padding:10px 20px;border-radius:10px;text-decoration:none'>📢 Message Likho</a><h2>Students - Total: "+str(len(students))+"</h2><div style='overflow:auto'><table style='width:100%;background:white;border-collapse:collapse'><tr style='background:#1e3a8a;color:white'><th>No.</th><th>Name</th><th>Father</th><th>Mother</th><th>Mobile</th><th>Course</th><th>Address</th><th>Fees</th><th>Action</th></tr>"+rows+"</table></div><br><iframe src='"+SHEET_LINK+"' style='width:100%;height:700px'></iframe></div>"
    return page(b)
@app.route('/admin/upi', methods=['GET','POST'])
def admin_upi():
    if not session.get('admin'): return redirect(url_for('admin'))
    if request.method=='POST':
        n=request.form.get('upi','').strip()
        if n and len(n)>=10: set_upi(n); return page("<div style='padding:40px;text-align:center'><h1 style='color:green'>UPI Badal Gaya! "+n+"</h1><a href='/admin'>Admin Mein Jao</a></div>")
        return page("<div style='padding:40px;text-align:center'><h1 style='color:red'>Sahi Number Dalo</h1><a href='/admin/upi'>Dobara</a></div>")
    return page("<div style='padding:40px;max-width:600px;margin:0 auto'><div style='background:white;padding:30px;border-radius:18px;text-align:center'><h1>UPI Edit</h1><p style='font-size:22px'>Abhi Ka: <b>"+get_upi()+"</b></p><form method='POST'><input name='upi' value='"+get_upi()+"' required style='padding:16px;width:90%;font-size:24px;text-align:center'><br><br><button style='background:#0ea5e9;color:white;padding:14px 30px;border:none;border-radius:12px;font-weight:bold;font-size:22px'>Save Karo</button></form></div></div>")
@app.route('/admin/edit', methods=['GET','POST'])
def edit_pass():
    if request.method=='POST':
        dob=request.form.get('dob','').strip(); new=request.form.get('new','').strip()
        if dob in ["22-06-1989","22/06/1989","1989-06-22","22061989"] and new: set_pass(new); session.pop('admin',None); return page("<div style='padding:40px;text-align:center'><h1 style='color:green'>Password Edit Ho Gaya!</h1><a href='/admin'>Login Karo</a></div>")
        return page("<div style='padding:40px;text-align:center'><h1 style='color:red'>Date Of Birth Galat Hai!</h1><a href='/admin/edit'>Dobara Karo</a></div>")
    return page("<div style='padding:40px;max-width:500px;margin:0 auto'><div style='background:white;padding:30px;border-radius:18px;text-align:center'><h1>Password Edit Karo</h1><form method='POST'><input name='dob' placeholder='Date Of Birth' required style='padding:16px;width:90%;font-size:22px'><br><br>"+eye_field('pass2','new','Naya Password')+"<br><br><button style='background:#f59e0b;color:white;padding:14px 30px;border:none;border-radius:12px;font-weight:bold;font-size:22px'>Save Karo</button></form></div></div>")
@app.route('/admin/logout')
def admin_logout():
    session.pop('admin',None); return page("<div style='padding:40px;text-align:center'><h1>Logout Ho Gaya!</h1><a href='/' style='font-size:22px'>Home Jao</a></div>")
@app.route('/success')
def success():
    fid=request.args.get('id',''); f,photo=load_admission_form(fid) if fid else ({},"")
    b="<div style='padding:20px;max-width:850px;margin:0 auto'><div style='background:white;padding:25px;border-radius:20px'><h1 style='color:green;text-align:center'>Form Jama Ho Gaya!</h1><p style='text-align:center;font-size:24px'>Dhanyavad "+f.get('name','')+"!</p><table style='width:100%;font-size:22px'>"
    for k,l in [('name','Naam'),('father','Father'),('mother','Mother'),('dob','DOB'),('mobile','Mobile'),('course','Course'),('address','Address'),('paymode','Fees Kaise Di'),('txn','UTR')]:
        b+="<tr><td style='padding:10px;border:1px solid #ddd;font-weight:bold'>"+l+"</td><td style='padding:10px;border:1px solid #ddd'>"+f.get(k,'')+"</td></tr>"
    b+="</table>"
    if photo: b+="<div style='text-align:center'><img src='"+photo+"' style='width:160px;height:180px;object-fit:cover;border-radius:12px;border:4px solid #22c55e'></div>"
    b+="<div style='text-align:center;margin-top:15px'><button onclick='window.print()' style='background:#1e3a8a;color:white;padding:14px 30px;border:none;border-radius:12px;font-weight:bold;font-size:22px'>Print Karo</button> <a href='/' style='background:#22c55e;color:white;padding:14px 30px;border-radius:12px;text-decoration:none;font-weight:bold;font-size:22px'>Home Jao</a></div></div></div>"
    return page(b)
if __name__=='__main__': app.run(host='0.0.0.0',port=5000)
