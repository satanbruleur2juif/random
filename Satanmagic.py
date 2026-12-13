import argparse,ast,dis,importlib.util,glob,importlib.metadata,json,marshal,math,os,queue,random,re,shutil,struct,subprocess,sys,threading,time,traceback,types,zipfile,zlib,base64,bz2,lzma,binascii,codecs,io,colorsys,tokenize;VERSION='2.1';TITLE='SATAN MAGIC V.%s'%VERSION;LOGO=[]
try:import msvcrt
except ImportError:msvcrt=None
if getattr(sys,'frozen',False):BASE_DIR=os.path.dirname(sys.executable)
else:BASE_DIR=os.path.dirname(os.path.abspath(__file__))
PY=sys.executable;OUT_DIR=os.path.join(BASE_DIR,'tool','satanmagic','out');CONFIG_FILE=os.path.join(BASE_DIR,'satanmagic.json');STARS=['                .       ✦       .         *        .        ','        *           .         ·      .         .           '];COLOR=True;_INITIAL_CP=None
def setup_console():
	'Force UTF-8 + VT processing. Survives cp1252 / cp850 consoles.';global _INITIAL_CP
	for E in(sys.stdout,sys.stderr):
		try:E.reconfigure(encoding='utf-8',errors='replace')
		except Exception:pass
	if os.name=='nt':
		try:import ctypes as B;A=B.windll.kernel32;_INITIAL_CP=A.GetConsoleOutputCP();A.SetConsoleOutputCP(65001);A.SetConsoleCP(65001)
		except Exception:pass
		try:
			import ctypes as B;A=B.windll.kernel32;C=A.GetStdHandle(-11);D=B.c_uint32()
			if A.GetConsoleMode(C,B.byref(D)):A.SetConsoleMode(C,D.value|1|4)
		except Exception:pass
def restore_console():
	if os.name=='nt'and _INITIAL_CP:
		try:import ctypes as A;A.windll.kernel32.SetConsoleOutputCP(_INITIAL_CP);A.windll.kernel32.SetConsoleCP(_INITIAL_CP)
		except Exception:pass
	try:sys.stdout.write(reset_color()+'\n');sys.stdout.flush()
	except Exception:pass
def clear_screen():
	if os.name=='nt':os.system('cls')
	else:sys.stdout.write('\x1b[2J\x1b[H');sys.stdout.flush()
_FONT_RAW='\nA= ▄▄▄      |▒████▄    |▒██  ▀█▄  |░██▄▄▄▄██ | ▓█   ▓██▒| ▒▒   ▓▒█░|  ▒   ▒▒ ░|  ░   ▒   |      ░  ░|\nB= ▄▄▄▄   |▓█████▄ |▒██▒ ▄██|▒██░█▀  |░▓█  ▀█▓|░▒▓███▀▒|▒░▒   ░ | ░    ░ | ░      |      ░ |\nC= ▄████▄  |▒██▀ ▀█  |▒▓█    ▄ |▒▓▓▄ ▄██▒|▒ ▓███▀ ░|░ ░▒ ▒  ░|  ░  ▒   |░        |░ ░      |░        |\nD=▓█████▄ |▒██▀ ██▌|░██   █▌|░▓█▄   ▌|░▒████▓ | ▒▒▓  ▒ | ░ ▒  ▒ | ░ ░  ░ |   ░    | ░      |\nE=▓█████ |▓█   ▀ |▒███   |▒▓█  ▄ |░▒████▒|░░ ▒░ ░| ░ ░  ░|   ░   |   ░  ░|       |\nF=  █████▒|▓██   ▒ |▒████ ░ |░▓█▒  ░ |░▒█░    | ▒ ░    | ░      | ░ ░    |        |        |\nG=  ▄████ | ██▒ ▀█▒|▒██░▄▄▄░|░▓█  ██▓|░▒▓███▀▒| ░▒   ▒ |  ░   ░ |░ ░   ░ |      ░ |        |\nH= ██░ ██ |▓██░ ██▒|▒██▀▀██░|░▓█ ░██ |░▓█▒░██▓| ▒ ░░▒░▒| ▒ ░▒░ ░| ░  ░░ ░| ░  ░  ░|        |\nI= ██▓|▓██▒|▒██▒|░██░|░██░|░▓  | ▒ ░| ▒ ░| ░  |    |\nJ= ▄▄▄██▀▀▀|   ▒██   |   ░██   |▓██▄██▓  | ▓███▒   | ▒▓▒▒░   | ▒ ░▒░   | ░ ░ ░   | ░   ░   |         |\nK= ██ ▄█▀| ██▄█▒ |▓███▄░ |▓██ █▄ |▒██▒ █▄|▒ ▒▒ ▓▒|░ ░▒ ▒░|░ ░░ ░ |░  ░   |       |\nL= ██▓    |▓██▒    |▒██░    |▒██░    |░██████▒|░ ▒░▓  ░|░ ░ ▒  ░|  ░ ░   |    ░  ░|        |\nM= ███▄ ▄███▓|▓██▒▀█▀ ██▒|▓██    ▓██░|▒██    ▒██ |▒██▒   ░██▒|░ ▒░   ░  ░|░  ░      ░|░      ░   |       ░   |           |\nN= ███▄    █ | ██ ▀█   █ |▓██  ▀█ ██▒|▓██▒  ▐▌██▒|▒██░   ▓██░|░ ▒░   ▒ ▒ |░ ░░   ░ ▒░|   ░   ░ ░ |         ░ |           |\nO= ▒█████  |▒██▒  ██▒|▒██░  ██▒|▒██   ██░|░ ████▓▒░|░ ▒░▒░▒░ |  ░ ▒ ▒░ |░ ░ ░ ▒  |    ░ ░  |         |\nP= ██▓███  |▓██░  ██▒|▓██░ ██▓▒|▒██▄█▓▒ ▒|▒██▒ ░  ░|▒▓▒░ ░  ░|░▒ ░     |░░       |         |         |\nQ=  █████  |▒██▓  ██▒|▒██▒  ██░|░██  █▀ ░|░▒███▒█▄ |░░ ▒▒░ ▒ | ░ ▒░  ░ |   ░   ░ |    ░    |         |\nR= ██▀███  |▓██ ▒ ██▒|▓██ ░▄█ ▒|▒██▀▀█▄  |░██▓ ▒██▒|░ ▒▓ ░▒▓░|  ░▒ ░ ▒░|  ░░   ░ |   ░     |         |\nS=  ██████ |▒██    ▒ |░ ▓██▄   |  ▒   ██▒|▒██████▒▒|▒ ▒▓▒ ▒ ░|░ ░▒  ░ ░|░  ░  ░  |      ░  |         |\nT=▄▄▄█████▓|▓  ██▒ ▓▒|▒ ▓██░ ▒░|░ ▓██▓ ░ |  ▒██▒ ░ |  ▒ ░░   |    ░    |  ░      |         |         |\nU= █    ██ | ██  ▓██▒|▓██  ▒██░|▓▓█  ░██░|▒▒█████▓ |░▒▓▒ ▒ ▒ |░░▒░ ░ ░ | ░░░ ░ ░ |   ░     |         |\nV= ██▒   █▓|▓██░   █▒| ▓██  █▒░|  ▒██ █░░|   ▒▀█░  |   ░ ▐░  |   ░ ░░  |     ░░  |      ░  |     ░   |\nW= █     █░|▓█░ █ ░█░|▒█░ █ ░█ |░█░ █ ░█ |░░██▒██▓ |░ ▓░▒ ▒  |  ▒ ░ ░  |  ░   ░  |    ░    |         |\nX=▒██   ██▒|▒▒ █ █ ▒░|░░  █   ░| ░ █ █ ▒ |▒██▒ ▒██▒|▒▒ ░ ░▓ ░|░░   ░▒ ░| ░    ░  | ░    ░  |         |\nY=▓██   ██▓| ▒██  ██▒|  ▒██ ██░|  ░ ▐██▓░|  ░ ██▒▓░|   ██▒▒▒ | ▓██ ░▒░ | ▒ ▒ ░░  | ░ ░     | ░ ░     |\nZ=▒███████▒|▒ ▒ ▒ ▄▀░|░ ▒ ▄▀▒░ |  ▄▀▒   ░|▒███████▒|░▒▒ ▓░▒░▒|░░▒ ▒ ░ ▒|░ ░ ░ ░ ░|  ░ ░    |░        |\n0= ▄▄▄▄  |▓█████▄|▒██  ▀█|░██▄▄▄█| ▓█   ▓| ▒▒   ▓|  ▒   ▒|  ░   ▒|  █████|       |\n1=    ▄▄|  ▄███|    ███|    ███|    ███|    ███|    ███|    ███|  ▄█████|       |\n.=   |   |   |   |██▓|▒▓▒|░▒ |░  | ░ | ░ |\n = | | | | | | | | |\n';ROWS=10;FONT={}
for _line in _FONT_RAW.strip('\n').split('\n'):
	if'='not in _line:continue
	_ch,_data=_line.split('=',1);FONT[_ch]=_data.split('|')[:ROWS]
_SQ_PRIO={' ':0,'░':1,'▒':2,'▄':3,'▀':3,'▓':4,'█':5}
def _squeeze_glyph(glyph,factor):
	A=factor;B=[]
	for C in glyph:
		D=[]
		for E in range(0,len(C),A):F=C[E:E+A];D.append(max(F,key=lambda c:_SQ_PRIO.get(c,0)))
		B.append(''.join(D).rstrip())
	return B
def render_text(text,factor=1):
	C=factor;D=[]
	for G in text.upper():
		A=FONT.get(G,FONT[' ']);B=max(len(A)for A in A);A=[A.ljust(B)for A in A]
		if C>1:A=_squeeze_glyph(A,C)
		B=max(len(A)for A in A)if A else 1;D.append([A.ljust(B)for A in A])
	E=['']*ROWS
	for A in D:
		for F in range(ROWS):E[F]+=A[F]+' '
	return[A.rstrip()for A in E]
def _make_satanmagic_logo():
	'Construit le wordmark SATANMAGIC avec la police pixel deja integree.';E=render_text('SATANMAGIC',factor=2);A=max((len(A)for A in E),default=1);B=[' .       *          .       ✦       .        *'.center(A),'       ·        .          ·       .'.center(A),''];B.extend(B.center(A)for B in E);H=(2,2),(8,4),(15,3),(23,5),(31,2),(39,4),(48,3),(54,2)
	for C in range(1,6):
		F=[' ']*A
		for(I,(G,D))in enumerate(H):
			if C<=D and G<A:F[G]=('▒'if C<D else'░')if I%2 else'▓'if C<D else'▒'
		B.append(''.join(F).rstrip())
	return B
LOGO=_make_satanmagic_logo()
def build_banner(title,author,max_width):
	G=max_width;F=author;E=title;D=1;B=render_text(E,1)
	while max(len(A)for A in B)>G-2 and D<3:D+=1;B=render_text(E,D)
	A=max(len(A)for A in B)
	if A>G-2:return None
	C=[B.center(A)[:A].rstrip()for B in STARS];C.append('');C+=[B.center(A)for B in B]
	if F:C+=['',F.center(A)]
	return C
def compact_banner(title,author,width):A=width;A=max(24,A);return['',title.center(A).rstrip(),author.center(A).rstrip(),'']
def rgb_escape(r,g,b):
	if not COLOR:return''
	return'\x1b[38;2;%d;%d;%dm'%(r,g,b)
def reset_color():
	if not COLOR:return''
	return'\x1b[0m'
def bold(s):return s if not COLOR else'\x1b[1m'+s+'\x1b[0m'
def dim(s):return s if not COLOR else'\x1b[38;2;110;110;110m'+s+'\x1b[0m'
def blend_color(c1,c2,t):A=c1;t=max(.0,min(1.,t));return int(A[0]+(c2[0]-A[0])*t),int(A[1]+(c2[1]-A[1])*t),int(A[2]+(c2[2]-A[2])*t)
def gradient(start_color,end_color,steps):A=steps;A=max(1,A);return[blend_color(start_color,end_color,B/max(1,A-1))for B in range(A)]
THEMES={'Néon':{'banner':((135,206,250),(138,43,226)),'box':((255,140,0),(138,43,226)),'accent':(0,255,255)},'Cyber':{'banner':((0,255,200),(255,0,180)),'box':((255,0,120),(0,200,255)),'accent':(255,80,200)},'Matrix':{'banner':((0,255,70),(0,120,30)),'box':((0,220,60),(0,90,20)),'accent':(120,255,120)},'Feu':{'banner':((255,230,0),(255,30,0)),'box':((255,180,0),(200,0,0)),'accent':(255,200,0)},'Glace':{'banner':((200,240,255),(0,90,200)),'box':((120,200,255),(0,40,120)),'accent':(180,230,255)},'Or':{'banner':((255,240,150),(180,120,0)),'box':((255,210,90),(140,90,0)),'accent':(255,220,120)},'Sang':{'banner':((255,120,120),(120,0,0)),'box':((220,40,40),(60,0,0)),'accent':(255,90,90)},'Rainbow':{'banner':((255,0,0),(150,0,255)),'box':((0,255,200),(255,0,150)),'accent':(255,255,255)},'Monochrome':{'banner':((255,255,255),(90,90,90)),'box':((200,200,200),(70,70,70)),'accent':(220,220,220)}};DEFAULT_THEME='Néon'
def resolve_theme(name):return THEMES.get(name)or THEMES[DEFAULT_THEME]
def animate_rainbow(steps=360):
	A=steps;B=0
	while True:C,D,E=colorsys.hsv_to_rgb(B%A/float(A),.85,1.);yield(int(C*255),int(D*255),int(E*255));B+=1
def adjust_brightness(color,factor):A=factor;B,C,D=color;return max(0,min(255,int(B*A))),max(0,min(255,int(C*A))),max(0,min(255,int(D*A)))
GLITCH_CHARS='@#$%&*+=-?/\\|<>[]{}01'
def glitch_text(line,intensity):
	A=''
	for B in line:
		if B!=' 'and random.random()<intensity:A+=random.choice(GLITCH_CHARS)
		else:A+=B
	return A
def ascii_glitch_intro(ascii_lines,duration=1.2):
	A=20;C=max(.01,duration/A);sys.stdout.write('\x1b[2J\x1b[H')
	for D in range(A):
		B=D/(A-1);E,F,G=blend_color((138,43,226),(0,120,255),B);sys.stdout.write('\x1b[H')
		for H in ascii_lines:sys.stdout.write('%s%s%s\n'%(rgb_escape(E,F,G),glitch_text(H,1.-B),reset_color()))
		sys.stdout.write('\x1b[J');sys.stdout.flush();time.sleep(C)
	time.sleep(.05)
def animate_color_cycle(c1,c2,steps=100):
	C=steps;A,B=0,1
	while True:
		yield blend_color(c1,c2,A/max(1,C-1));A+=B
		if A>=C-1:B=-1
		elif A<=0:B=1
def animate_float_cycle(a,b,steps=100):
	C=steps;A,B=0,1
	while True:
		yield a+(b-a)*(A/max(1,C-1));A+=B
		if A>=C-1:B=-1
		elif A<=0:B=1
def edge_mask_for(box_width,box_height,step,frac=.7):A=2*(box_width+box_height-2);B=max(1,int(A*frac));return[(C-step)%A<B for C in range(A)]
def build_box(title,items,box_width,box_height=None,padding=2):
	B=box_height;C=max(8,box_width-2);A=[title.center(C)[:C],'─'*C]
	for D in items:A.append((' '*padding+D).ljust(C)[:C])
	if B is None:B=len(A)
	B=max(3,B)
	if len(A)<B:A+=[' '*C]*(B-len(A))
	else:A=A[:B]
	return A
def _shimmer_text(text,base_rgb,phase,spread=10):
	B=text;C=len(B)
	if C==0 or not COLOR:return B
	E=phase%max(1,C);D=[]
	for(F,G)in enumerate(B):A=abs(F-E);A=min(A,C-A);H=max(.0,1.-A/max(1,spread));I,J,K=adjust_brightness(base_rgb,.65+.95*H);D.append('%s%s'%(rgb_escape(I,J,K),G))
	D.append(reset_color());return''.join(D)
def render_frame(ascii_lines,box,color_escape,edge_mask,box_width,box_height,padding,left_margin=2,box_colors=None,selected_box=None,shimmer_phase=0,pulse=1.,ascii_offset_x=0):
	K=box_height;H=box_colors;G=edge_mask
	if H is None:H=[None]
	B=[]
	for O in ascii_lines or[]:B.append('%s%s%s%s'%(color_escape,' '*max(0,int(ascii_offset_x)),O,reset_color()))
	B.append('');C=max(1,box_width-2)
	for D in range(K+2):
		F=H[0]if H else None
		if isinstance(F,list):E=F[min(D,len(F)-1)]
		elif F is not None:E=F
		else:E=135,206,250
		if selected_box is not None:E=adjust_brightness(E,1.05+.35*max(.0,min(1.,pulse)))
		I=rgb_escape(*E)
		if D==0:J=['─'if A<len(G)and G[A]else' 'for A in range(C)];B.append('%s╭%s╮%s'%(I,''.join(J),reset_color()))
		elif D==K+1:
			J=[]
			for P in range(C):N=C+(K-1)+(C-P);J.append('─'if N<len(G)and G[N]else' ')
			B.append('%s╰%s╯%s'%(I,''.join(J),reset_color()))
		else:
			Q=box[D-1]if 0<=D-1<len(box)else'';A=Q[:C].ljust(C)
			if D-1==0 or A.lstrip().startswith('▶'):L=len(A)-len(A.lstrip(' '));M=len(A)-len(A.rstrip(' '));R=A[L:len(A)-M]if M>0 else A[L:];S=_shimmer_text(R,E,shimmer_phase,spread=8);B.append('%s│%s%s%s%s│%s'%(I,' '*L,S,' '*M,'',reset_color()))
			else:B.append('%s│%s│%s'%(I,A,reset_color()))
	return'\n'.join(' '*left_margin+A if A else A for A in B)
ANSI_RE=re.compile('\\x1b\\[[0-9;]*m')
def strip_ansi(text):return ANSI_RE.sub('',text)
def fit_line(line,width):
	"Tronque une ligne à 'width' caractères visibles, codes ANSI préservés.";D=width;A=line
	if D<=0:return''
	if len(strip_ansi(A))<=D:return A
	C=[];F=0;B=0
	while B<len(A):
		E=ANSI_RE.match(A,B)
		if E:C.append(E.group(0));B=E.end();continue
		if F>=D:break
		C.append(A[B]);F+=1;B+=1
	C.append('\x1b[0m');return''.join(C)
def paint(frame,extra='',width=None):
	"Redessine l'écran sans laisser de résidus ni de retour à la ligne parasite.";C=extra;A=width
	try:
		A=A or shutil.get_terminal_size(fallback=(120,44)).columns;A=max(20,A-1);E=frame+('\n'+C if C else'');D=[]
		for B in E.split('\n'):B=fit_line(B,A);F=A-len(strip_ansi(B));D.append(B+' '*max(0,F))
		sys.stdout.write('\x1b[H'+'\n'.join(D)+'\n\x1b[J');sys.stdout.flush()
	except Exception:pass
STRING_RE=re.compile(b'[\\x20-\\x7e]{5,}');HUNT_RE=re.compile('licen|licence|trial|essai|expir|serial|activat|valid|demo|limit|unlock|regist|enregistr|hwid|machine.?id|check.?key|crack|keygen|premium|subscri',re.I);HINT_RE=re.compile('licen|licence|trial|essai|activat|auth|valid|demo|premium|subscri|check|key|expir|serial|regist',re.I);VENDOR_ROOTS={'requests','urllib3','certifi','charset_normalizer','idna','setuptools','packaging','pkg_resources','_distutils_hack','distutils','cryptography','PIL','cffi','pycparser','mutagen','webview','pythonnet','clr_loader','clr','pip','wheel','six','yaml','lxml','numpy','pandas','dateutil','babel','tkinter','email','http','urllib','xml','importlib','json','logging','unittest','asyncio'};LICENSE_RE=re.compile('licen[cs]e|trial|expir|serial|activat|regist|enregistr|hwid|machine.?id|subscri|premium|unlock|keygen|crack|check.?key|auth|valid|demo|essai',re.I);LIVE_LINES=[]
def _emit(msg):
	'Ajoute une ligne au journal live (thread-safe enough sous GIL).'
	try:
		LIVE_LINES.append(str(msg))
		if len(LIVE_LINES)>800:del LIVE_LINES[:-800]
	except Exception:pass
class LiveLog(list):
	'Liste de rapport qui alimente aussi le panneau de logs live.'
	def append(A,item):list.append(A,str(item));_emit(item)
def _module_root(name):A=str(name).replace('\\','/');A=A.split('/')[-1].split(':')[0];return A.split('.')[0].strip().lower()
PYI_MAGIC=b'MEI\x0c\x0b\n\x0b\x0e';COOKIE_LEN=88;PYC_MAGIC=importlib.util.MAGIC_NUMBER;TOC_TYPES=set('sMmzxbdZtoa');SWAPS=[(b'trial',b'valid'),(b'expired',b'valid  '),(b'expire',b'valid '),(b'demo',b'full'),(b'unlicensed',b'licensed  '),(b'Trial',b'Valid'),(b'DEMO',b'FULL')];PYC_MAGICS={270:b'\x03\xf3\r\n',350:b'\x16\r\r\n',360:b'3\r\r\n',370:b'\xf2\r\r\n',371:b'\xf2\r\r\n',372:b'\xf2\r\r\n',373:b'\xf2\r\r\n',380:b'U\r\r\n',390:b'a\r\r\n',3100:b'o\r\r\n',3110:b'\xa7\r\r\n',3120:b'\xcb\r\r\n',3130:b'\xf3\r\r\n',3140:b'+\x0e\r\n'}
def pyc_magic_for(pyver):
	"Retourne le magic .pyc connu, sans fabriquer un en-tete d'une autre version.";A=pyver
	if not A:return None
	B=A*10 if A<1000 else A;C=PYC_MAGICS.get(B)
	if C is not None:return C
	D=sys.version_info.major*100+sys.version_info.minor;return PYC_MAGIC if B==D else None
def _has_pyc_header(blob):
	A=blob
	if not isinstance(A,(bytes,bytearray))or len(A)<8:return False
	return bytes(A[:4])in set(PYC_MAGICS.values())|{PYC_MAGIC}
def _safe_name(name):
	'Normalise un nom extrait pour eviter les chemins absolus et traversants.';B=str(name or'').replace('\\','/').replace('\x00','_');B=re.sub('^[A-Za-z]:','',B).lstrip('/');C=[]
	for A in B.split('/'):
		if not A or A=='.':continue
		if A=='..':A='_up_'
		A=A.replace(':','_');C.append(A[:180])
	return os.path.join(*(C or['unnamed']))
def _safe_archive_write(root,name,data,max_size=256*1024*1024):
	"Ecrit une entree d'archive sous root apres validation du chemin et de la taille.";A=data
	if not isinstance(A,(bytes,bytearray))or len(A)>max_size:raise ValueError('entree d archive trop volumineuse ou invalide')
	B=os.path.abspath(root);D=_safe_name(name);C=os.path.abspath(os.path.join(B,D))
	try:
		if os.path.commonpath((B,C))!=B:raise ValueError('chemin d archive hors du dossier de sortie')
	except ValueError:raise ValueError('chemin d archive hors du dossier de sortie')
	_write(C,bytes(A));return C
def _safe_extract_zip(zf,dest,max_total=512*1024*1024,max_entry=128*1024*1024):
	'Extraction ZIP bornee; ignore les liens symboliques et chemins dangereux.';B=max_entry;C=0;D=0
	for A in zf.infolist():
		if A.is_dir():continue
		F=A.external_attr>>16&61440
		if F==40960:continue
		if A.file_size<0 or A.file_size>B:continue
		C+=A.file_size
		if C>max_total:raise ValueError('limite totale d extraction ZIP depassee')
		E=zf.read(A)
		if len(E)!=A.file_size:raise ValueError('taille ZIP incoherente')
		_safe_archive_write(dest,A.filename,E,max_size=B);D+=1
	return D
class Entry:
	__slots__='typ','name','offset','csize','usize','flag'
	def __init__(A,typ,name,offset,csize,usize,flag):A.typ=typ;A.name=name;A.offset=offset;A.csize=csize;A.usize=usize;A.flag=flag
	def __repr__(A):return'Entry(%s,%r,%d,%d,%d,%d)'%(A.typ,A.name,A.offset,A.csize,A.usize,A.flag)
def _entry_from(blob,pos,length):
	D=length;B=blob;A=pos
	if D<18:return None
	E=chr(B[A+17])
	if E not in TOC_TYPES:return None
	C=B[A+18:A+D].split(b'\x00',1)[0]
	if not C or any(A<32 or A>126 for A in C):return None
	return Entry(E,C.decode('ascii','replace'),int.from_bytes(B[A+4:A+8],'big'),int.from_bytes(B[A+8:A+12],'big'),int.from_bytes(B[A+12:A+16],'big'),B[A+16])
def _entry_at(blob,pos,limit):
	C=limit;A=pos
	if A<0 or A+18>C:return None
	B=int.from_bytes(blob[A:A+4],'big')
	if B<18 or A+B>C:return None
	return _entry_from(blob,A,B)
def _parse_toc(blob,pos,end):
	'Retourne (entries, position_fin_reelle).';A=pos;C=[]
	while A+18<=end:
		B=int.from_bytes(blob[A:A+4],'big')
		if B<18 or A+B>end:break
		D=_entry_from(blob,A,B)
		if D is None:break
		C.append(D);A+=B
	return C,A
def _candidate_keys(raw,limit=64):'Quelques clés XOR plausibles pour les archives obfusquées.';yield from range(1,min(256,limit))
def _pyi_cookie_at(blob,pos):
	B=blob;A=pos
	if A<0 or A+COOKIE_LEN>len(B)or B[A:A+8]!=PYI_MAGIC:return None
	C=int.from_bytes(B[A+8:A+12],'big');F=int.from_bytes(B[A+12:A+16],'big');D=int.from_bytes(B[A+16:A+20],'big');E=int.from_bytes(B[A+20:A+24],'big');G=B[A+24:A+COOKIE_LEN].split(b'\x00',1)[0]
	if not COOKIE_LEN<=C<=len(B):return None
	if not 0<D<=256*1024*1024:return None
	if not 200<=E<=4000:return None
	return C,F,D,E,G
def _is_plain_toc(blob,pos,end,limit):return _parse_toc(blob,pos,end)[1]==end
def _pyi_archive(blob):
	"Localise l'archive PyInstaller. Retourne (base, entries, key, pyver, lib).";A=blob
	if PYI_MAGIC not in A:raise ValueError('aucune signature PyInstaller (MEI)')
	L=0;B=len(A)
	while L<32:
		B=A.rfind(PYI_MAGIC,0,B)
		if B<0:break
		L+=1;M=_pyi_cookie_at(A,B)
		if M is None:continue
		N,S,F,G,H=M;O=B+COOKIE_LEN;T=[('pkg',O-N),('post',B+COOKIE_LEN),('pre',B-N)]
		for(U,C)in T:
			if C<0:continue
			D=C+S
			if D<0 or D+F>O:continue
			E,I=_parse_toc(A,D,D+F)
			if E and I==D+F:return C,E,None,G,H
			P=A[D:D+F]
			for Q in _candidate_keys(P):
				J=bytes(A^Q for A in P);E,I=_parse_toc(J,0,len(J))
				if E and I==len(J):return C,E,Q,G,H
		K=_toc_before_cookie(A,B)
		if K:
			C=_base_from_chain(K)
			if C is not None:return C,K[1],None,G,H
	R=_pyi_carve(A)
	if R:return R
	raise ValueError('archive PyInstaller illisible (cookie invalide)')
def _toc_before_cookie(blob,cookie_pos):
	"Fallback : remonte la chaîne d'entrées qui se termine au cookie.";F=cookie_pos;E=blob;B=F;C=[]
	for M in range(20000):
		A=None;G=256
		while G<=16384 and A is None:
			I=max(0,B-G)
			for D in range(B-18,I-1,-1):
				J=_entry_at(E,D,B)
				if J is None:continue
				K=int.from_bytes(E[D:D+4],'big')
				if D+K==B:A=D;break
			if A is None:G*=2
		if A is None:break
		C.append(A);B=A
	if not C:return None
	C.reverse();H,L=_parse_toc(E,C[0],F)
	if H and L==F:return C[0],H
	return None
def _base_from_chain(chain):
	'Déduit le début des données : la TOC suit immédiatement le dernier blob.';B,D=chain;C=[A.offset+A.csize for A in D if A.csize>0]
	if not C:return None
	A=B-max(C)
	if A<0 or A>B:return None
	return A
def _pyi_carve(blob):
	'Dernier recours : repère PYZ.pyz / PYZ-00.pyz et remonte la TOC.';A=blob
	for D in(b'PYZ-00.pyz',b'PYZ.pyz'):
		B=A.find(D)
		while B>=0:
			E=B-18;F=_entry_at(A,E,len(A))
			if F and F.name in('PYZ-00.pyz','PYZ.pyz'):
				C=_toc_before_cookie(A,E)
				if C:
					G=_base_from_chain(C)
					if G is not None:return G,C[1],None,313,b'python3.dll'
			B=A.find(D,B+1)
	return None
def _decode_python_source(blob):
	"Decode et valide une source Python sans jamais l'executer.";C=blob
	if isinstance(C,str):A=C
	else:
		try:
			B=bytes(C)
			if not B or len(B)>64*1024*1024 or b'\x00'in B[:4096]:return None
			D,E=tokenize.detect_encoding(io.BytesIO(B).readline);A=B.decode(D)
		except(SyntaxError,UnicodeDecodeError,LookupError,TypeError,ValueError):return None
	if not A or'\x00'in A[:4096]:return None
	try:compile(A,'<python-source-check>','exec',dont_inherit=True)
	except(SyntaxError,ValueError,TypeError):return None
	return A
def _is_valid_pyc_blob(blob):
	"Confirme qu'un fichier possede un en-tete .pyc et un code object lisible.";A=blob
	if not isinstance(A,(bytes,bytearray))or len(A)<20:return False
	B=bytes(A);D=set(PYC_MAGICS.values())|{PYC_MAGIC}
	if B[:4]not in D:return False
	for C in(16,12,8):
		if len(B)<=C:continue
		try:
			if isinstance(marshal.loads(B[C:]),types.CodeType):return True
		except Exception:continue
	return False
def _detect_blob(blob,path):
	A=blob;B=str(path).lower()
	if PYI_MAGIC in A:
		try:_pyi_archive(A);return'pyinstaller'
		except Exception:pass
	if A[:2]==b'MZ':
		if B.endswith('.pyd'):return'pyd'
		return'pe'
	if A[:4]==b'PYZ\x00':return'pyz'
	C=A[:4]in set(PYC_MAGICS.values())|{PYC_MAGIC}
	if B.endswith('.pyc')or C:return'pyc'if _has_pyc_header(A)else'unknown'
	if A[:4]==b'PK\x03\x04':return'zip'
	if _decode_python_source(A)is not None:return'py'
	return'unknown'
_LAUNCHER_SENTINEL='CRACK BY SATAN launcher';_LAUNCHER_CODE='#!/usr/bin/env python3\n# CRACK BY SATAN launcher (auto-generated)\n# Reorganise le dossier cracke puis lance l\'application.\n#   python main.py              -> reorganise + lance l\'entree detectee\n#   python main.py fichier.py   -> reorganise + lance ce fichier\nimport os\nimport sys\nimport glob\nimport runpy\nimport shutil\nimport subprocess\nimport importlib.util\nimport importlib.machinery\n\nHERE = os.path.dirname(os.path.abspath(__file__))\nNAME = os.path.basename(HERE)\nSTDLIB = set(getattr(sys, \'stdlib_module_names\', ()))\nSTDLIB_DIRS = {\'_pyrepl\', \'pydoc_data\', \'site-packages\', \'dist-packages\',\n               \'__pycache__\', \'_distutils_hack\'}\nSPECIAL = {\'_pyc\', \'_data\', \'_strings\', \'asar\', \'__pycache__\'}\nENTRY_STEMS = {\'app\', \'main\', \'__main__\', \'run\', \'start\', \'launcher\',\n               \'launch\', \'gui\', \'ui\', \'index\', \'entry\', \'_app_main\', \'app_main\'}\nMAGIC_VER = {\n    b\'\\xf2\\x0d\\x0d\\x0a\': \'3.7\',\n    b\'\\x55\\x0d\\x0d\\x0a\': \'3.8\',\n    b\'\\x61\\x0d\\x0d\\x0a\': \'3.9\',\n    b\'\\x6f\\x0d\\x0d\\x0a\': \'3.10\',\n    b\'\\xa7\\x0d\\x0d\\x0a\': \'3.11\',\n    b\'\\xcb\\x0d\\x0d\\x0a\': \'3.12\',\n    b\'\\xf3\\x0d\\x0d\\x0a\': \'3.13\',\n    b\'\\x2b\\x0e\\x0d\\x0a\': \'3.14\',\n}\n\ndef _find_python(ver):\n    try:\n        r = subprocess.run([\'py\', \'-%s\' % ver, \'-c\', \'import sys;print(sys.executable)\'],\n                           capture_output=True, text=True, timeout=10)\n        for line in (r.stdout or \'\').strip().splitlines():\n            line = line.strip()\n            if line and os.path.isfile(line):\n                return line\n    except Exception:\n        pass\n    la = os.environ.get(\'LOCALAPPDATA\', \'\')\n    cands = []\n    if la:\n        cands.append(os.path.join(la, \'Programs\', \'Python\', \'Python\' + ver.replace(\'.\', \'\'), \'python.exe\'))\n    cands.append(\'C:\\\\Python\' + ver.replace(\'.\', \'\') + \'\\\\python.exe\')\n    pf = os.environ.get(\'ProgramFiles\', \'\')\n    if pf:\n        cands.append(os.path.join(pf, \'Python\' + ver.replace(\'.\', \'\'), \'python.exe\'))\n    for c in cands:\n        if os.path.isfile(c):\n            return c\n    for name in (\'python\' + ver, \'python\' + ver.replace(\'.\', \'\')):\n        w = shutil.which(name)\n        if w:\n            return w\n    return None\n\ndef _parts(p):\n    return os.path.relpath(p, HERE).replace(\'\\\\\', \'/\').split(\'/\')\n\ndef _reorganize(root):\n    if not os.path.isdir(root):\n        return 0\n    moved = 0\n    for _ in range(3):\n        changed = 0\n        for dirpath, dirs, _files in os.walk(root):\n            for d in list(dirs):\n                if d in SPECIAL:\n                    continue\n                pkgdir = os.path.join(dirpath, d)\n                for ext in (\'.pyc\', \'.py\'):\n                    flat = os.path.join(dirpath, d + ext)\n                    init = os.path.join(pkgdir, \'__init__\' + ext)\n                    if os.path.isfile(flat):\n                        try:\n                            if not os.path.exists(init):\n                                os.replace(flat, init)\n                            else:\n                                os.remove(flat)\n                            changed += 1\n                        except Exception:\n                            pass\n                try:\n                    has_mod = any(fn.endswith((\'.py\', \'.pyc\')) for fn in os.listdir(pkgdir))\n                except Exception:\n                    has_mod = False\n                if has_mod and not any(os.path.isfile(os.path.join(pkgdir, \'__init__\' + ext))\n                                       for ext in (\'.py\', \'.pyc\')):\n                    try:\n                        open(os.path.join(pkgdir, \'__init__.py\'), \'w\').close()\n                        changed += 1\n                    except Exception:\n                        pass\n        moved += changed\n        if not changed:\n            break\n    return moved\n\ndef _merge_native():\n    """Fusionne les extensions natives de _data dans _pyc pour les packages communs."""\n    data = os.path.join(HERE, \'_data\')\n    pyc = os.path.join(HERE, \'_pyc\')\n    if not (os.path.isdir(data) and os.path.isdir(pyc)):\n        return 0\n    copied = 0\n    try:\n        tops = os.listdir(data)\n    except Exception:\n        return 0\n    for top in tops:\n        src_base = os.path.join(data, top)\n        dst_base = os.path.join(pyc, top)\n        flat = os.path.join(pyc, top + \'.pyc\')\n        if not os.path.exists(dst_base) and os.path.isdir(src_base) and os.path.isfile(flat):\n            try:\n                os.makedirs(dst_base)\n                os.replace(flat, os.path.join(dst_base, \'__init__.pyc\'))\n            except Exception:\n                pass\n        if not os.path.exists(dst_base):\n            continue\n        if os.path.isdir(src_base):\n            for dirpath, _dirs, files in os.walk(src_base):\n                rel = os.path.relpath(dirpath, data)\n                dst_dir = os.path.join(pyc, rel)\n                for f in files:\n                    sp = os.path.join(dirpath, f)\n                    dp = os.path.join(dst_dir, f)\n                    if os.path.exists(dp):\n                        continue\n                    try:\n                        if not os.path.isdir(dst_dir):\n                            os.makedirs(dst_dir)\n                        shutil.copy2(sp, dp)\n                        copied += 1\n                    except Exception:\n                        pass\n        elif os.path.isfile(src_base):\n            try:\n                if not os.path.exists(dst_base):\n                    shutil.copy2(src_base, dst_base)\n                    copied += 1\n            except Exception:\n                pass\n    return copied\n\n\n_DLL_HANDLES = []\n\n\ndef _add_dll_dirs():\n    """Ajoute _data/_pyc et chaque dossier contenant un .pyd/.dll a la recherche DLL."""\n    if os.name != \'nt\' or not hasattr(os, \'add_dll_directory\'):\n        return\n    dirs = []\n    seen = set()\n    for base in (os.path.join(HERE, \'_data\'), os.path.join(HERE, \'_pyc\'), HERE):\n        if os.path.isdir(base) and base not in seen:\n            seen.add(base)\n            dirs.append(base)\n    for base in (os.path.join(HERE, \'_pyc\'), os.path.join(HERE, \'_data\')):\n        if not os.path.isdir(base):\n            continue\n        for dirpath, _dirs, files in os.walk(base):\n            if dirpath in seen:\n                continue\n            if any(f.lower().endswith((\'.pyd\', \'.dll\')) for f in files):\n                seen.add(dirpath)\n                dirs.append(dirpath)\n    cur = os.environ.get(\'PATH\', \'\')\n    parts = cur.split(os.pathsep) if cur else []\n    missing = [d for d in dirs if d not in parts]\n    if missing:\n        new_path = os.pathsep.join(missing + parts)\n        if len(new_path) < 30000:\n            os.environ[\'PATH\'] = new_path\n    for d in dirs:\n        try:\n            _DLL_HANDLES.append(os.add_dll_directory(d))\n        except Exception:\n            pass\n\n\n\ndef _app_root():\n    try:\n        root_py = [f for f in os.listdir(HERE)\n                   if f.lower().endswith((\'.py\', \'.pyc\')) and f.lower() != \'main.py\'\n                   and os.path.isfile(os.path.join(HERE, f))]\n    except Exception:\n        root_py = []\n    if root_py:\n        return HERE\n    try:\n        subs = [d for d in os.listdir(HERE)\n                if d not in SPECIAL and os.path.isdir(os.path.join(HERE, d))]\n    except Exception:\n        subs = []\n    if len(subs) == 1:\n        return os.path.join(HERE, subs[0])\n    return HERE\n\ndef _setup():\n    root = _app_root()\n    _merge_native()\n    _reorganize(os.path.join(HERE, \'_pyc\'))\n    _reorganize(root)\n    if root != HERE:\n        _reorganize(HERE)\n    return root\n\ndef _is_junk(p):\n    if os.path.abspath(p) == os.path.abspath(__file__):\n        return True\n    parts = _parts(p)\n    stem = os.path.splitext(parts[-1])[0]\n    if stem.lower().startswith((\'pyi_\', \'pyimod\', \'pyiboot\')):\n        return True\n    idx = 1 if parts and parts[0] in (\'_pyc\', \'_data\', \'asar\') else 0\n    if idx < len(parts):\n        root = os.path.splitext(parts[idx])[0]\n        if root in STDLIB_DIRS or root in STDLIB:\n            return True\n    for d in parts[:-1]:\n        if d in STDLIB_DIRS:\n            return True\n    return False\n\ndef _marker(p):\n    try:\n        if p.lower().endswith(\'.py\'):\n            with open(p, \'r\', encoding=\'utf-8\', errors=\'ignore\') as f:\n                t = f.read()\n            return (\'__main__\' in t, \'__name__\' in t, len(t))\n        with open(p, \'rb\') as f:\n            b = f.read()\n        return (b\'__main__\' in b, b\'__name__\' in b, len(b))\n    except Exception:\n        return (False, False, 0)\n\ndef _score(p):\n    parts = _parts(p)\n    stem = os.path.splitext(parts[-1])[0]\n    has_main, has_name, size = _marker(p)\n    norm = \'\'.join(c for c in NAME.lower() if c.isalnum())\n    st = \'\'.join(c for c in stem.lower() if c.isalnum())\n    low = stem.lower()\n    s = 0.0\n    if low.startswith(\'_app_main\') or low.startswith(\'app_main\'):\n        s += 200\n    if st and norm and (st == norm or st.startswith(norm) or norm.startswith(st)):\n        s += 120\n    if low.startswith(\'patched_\'):\n        s += 70\n    if low in ENTRY_STEMS:\n        s += 60\n    if has_main and has_name:\n        s += 80\n    elif has_main:\n        s += 30\n    s -= 5 * (len(parts) - 1)\n    s += min(30.0, size / 20000.0)\n    if os.path.exists(os.path.splitext(p)[0] + \'.dis.txt\'):\n        s += 25\n    return s\n\ndef _files(root):\n    out = []\n    for base in (root, os.path.join(HERE, \'_pyc\'), HERE):\n        if os.path.isdir(base):\n            for ext in (\'.py\', \'.pyc\'):\n                out += glob.glob(os.path.join(base, \'**\', \'*\' + ext), recursive=True)\n    seen = set()\n    uniq = []\n    for p in out:\n        ap = os.path.abspath(p)\n        if ap not in seen and not _is_junk(p):\n            seen.add(ap)\n            uniq.append(p)\n    return uniq\n\ndef _pick(root):\n    for ext in (\'.py\', \'.pyc\'):\n        keep = os.path.join(root, \'_app_main\' + ext)\n        if os.path.isfile(keep):\n            if keep.lower().endswith(\'.py\'):\n                try:\n                    with open(keep, \'r\', encoding=\'utf-8\', errors=\'ignore\') as f:\n                        t = f.read(8000)\n                    if _is_launcher_text(t):\n                        continue\n                except Exception:\n                    pass\n            return keep\n    files = _files(root)\n    if not files:\n        return None\n    return max(files, key=_score)\n\nSENTINEL = \'CRACK BY SATAN launcher\'\n\n\ndef _is_launcher_text(text):\n    return (SENTINEL in text) or (\'def _setup()\' in text and \'def _pick(root)\' in text)\n\n\ndef _run(root, path):\n    try:\n        if hasattr(sys.stdout, \'reconfigure\'):\n            sys.stdout.reconfigure(encoding=\'utf-8\', errors=\'replace\')\n        if hasattr(sys.stderr, \'reconfigure\'):\n            sys.stderr.reconfigure(encoding=\'utf-8\', errors=\'replace\')\n    except Exception:\n        pass\n    if os.name == \'nt\':\n        try:\n            import ctypes\n            ctypes.windll.kernel32.SetConsoleOutputCP(65001)\n            ctypes.windll.kernel32.SetConsoleCP(65001)\n        except Exception:\n            pass\n    _add_dll_dirs()\n    folder = os.path.dirname(path)\n    for d in reversed((folder, os.path.join(HERE, \'_pyc\'), HERE, root,\n                       os.path.join(HERE, \'_data\'))):\n        if os.path.isdir(d) and d not in sys.path:\n            sys.path.insert(0, d)\n    sys.argv = [path]\n    if path.lower().endswith(\'.py\'):\n        runpy.run_path(path, run_name=\'__main__\')\n    else:\n        try:\n            with open(path, \'rb\') as f:\n                magic = f.read(4)\n        except Exception:\n            magic = importlib.util.MAGIC_NUMBER\n        if magic != importlib.util.MAGIC_NUMBER:\n            ver = MAGIC_VER.get(magic)\n            if ver:\n                if os.environ.get(\'SATANMAGIC_REEXEC\') != ver:\n                    interp = _find_python(ver)\n                    if interp and os.path.abspath(interp) != os.path.abspath(sys.executable):\n                        os.environ[\'SATANMAGIC_REEXEC\'] = ver\n                        os.environ[\'PYTHONUTF8\'] = \'1\'\n                        os.environ[\'PYTHONIOENCODING\'] = \'utf-8:replace\'\n                        os.execv(interp, [interp, os.path.abspath(__file__)] + sys.argv[1:])\n                print(\'[main.py] ce build est compile pour Python %s\' % ver)\n                print(\'[main.py] interpreteur actuel : %d.%d\' % (sys.version_info[0], sys.version_info[1]))\n                print(\'[main.py] installe Python %s ou lance : py -%s "%s"\' % (ver, ver, os.path.abspath(__file__)))\n                sys.exit(2)\n        name = \'__main__\'\n        loader = importlib.machinery.SourcelessFileLoader(name, path)\n        spec = importlib.util.spec_from_loader(name, loader)\n        mod = importlib.util.module_from_spec(spec)\n        sys.modules[name] = mod\n        loader.exec_module(mod)\n\ndef _tree():\n    for root, dirs, files in os.walk(HERE):\n        dirs[:] = [d for d in dirs if not d.startswith(\'__\')]\n        for f in sorted(files):\n            print(\'  \' + os.path.relpath(os.path.join(root, f), HERE))\n\nif __name__ == \'__main__\':\n    print(\'[main.py] CRACK BY SATAN\')\n    root = _setup()\n    if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):\n        target = sys.argv[1]\n    else:\n        target = _pick(root)\n    if not target:\n        print(\'[main.py] aucun point d entree dans\', HERE)\n        print(\'fichiers recuperes :\')\n        _tree()\n        sys.exit(1)\n    print(\'[main.py] entree detectee :\', os.path.relpath(target, HERE))\n    _run(root, target)\n';_LAUNCHER_PATCH="\ndef _score(p):\n    parts = _parts(p)\n    stem = os.path.splitext(parts[-1])[0]\n    has_main, has_name, size = _marker(p)\n    parent = os.path.basename(os.path.dirname(HERE))\n\n    def _norm(x):\n        return ''.join(c for c in str(x).lower() if c.isalnum())\n\n    norm = _norm(NAME)\n    pnorm = _norm(parent)\n    st = _norm(stem)\n    low = stem.lower()\n    s = 0.0\n    if low.startswith('_app_main') or low.startswith('app_main'):\n        s += 500\n    if st and ((pnorm and (st == pnorm or pnorm.startswith(st) or st.startswith(pnorm)))\n               or (norm and (st == norm or norm.startswith(st) or st.startswith(norm)))):\n        s += 300\n    if low.startswith('patched_'):\n        s += 80\n    if low in ENTRY_STEMS:\n        s += 70\n    if has_main and has_name:\n        s += 80\n    elif has_main:\n        s += 30\n    if stem.lower() in VENDOR_STEMS:\n        s -= 400\n    s -= 5 * (len(parts) - 1)\n    s += min(30.0, size / 20000.0)\n    return s\n\n\ndef _pick(root):\n    for ext in ('.py', '.pyc'):\n        keep = os.path.join(root, '_app_main' + ext)\n        if os.path.isfile(keep):\n            try:\n                with open(keep, 'r', encoding='utf-8', errors='ignore') as f:\n                    t = f.read(8000)\n                if _is_launcher_text(t):\n                    continue\n            except Exception:\n                pass\n            return keep\n    files = [p for p in _files(root)\n             if os.path.splitext(os.path.basename(p))[0].lower() not in VENDOR_STEMS]\n    if not files:\n        files = _files(root)\n    if not files:\n        return None\n    return max(files, key=_score)\n\n\nVENDOR_STEMS = {'typing_extensions', 'socks', 'bcrypt', 'certifi',\n                'charset_normalizer', 'requests', 'urllib3', 'cryptography',\n                'setuptools', 'packaging', 'idna', 'pip', 'wheel', 'six',\n                'yaml', 'lxml', 'numpy', 'pandas', 'dateutil', 'babel',\n                'pkg_resources', 'distutils', '_distutils_hack', 'clr_loader',\n                'clr', 'webview', 'pil'}\n";_LAUNCHER_CODE=_LAUNCHER_CODE.replace("if __name__ == '__main__':",_LAUNCHER_PATCH+"\nif __name__ == '__main__':")
def _is_launcher_text(text):A=text;return _LAUNCHER_SENTINEL in A or'def _setup()'in A and'def _pick(root)'in A
def write_launcher(dest):
	'Ecrit un main.py reorganisateur + lanceur. Preserve un vrai main.py en _app_main.py.';A=os.path.join(dest,'main.py');B=os.path.join(dest,'_app_main.py')
	try:
		if os.path.isfile(A):
			D=''
			try:
				with open(A,'r',encoding='utf-8',errors='ignore')as C:D=C.read(8000)
			except Exception:D=''
			if not _is_launcher_text(D)and not os.path.exists(B):
				try:os.replace(A,B)
				except Exception:pass
		if os.path.isfile(B):
			try:
				with open(B,'r',encoding='utf-8',errors='ignore')as C:E=C.read(8000)
				if _is_launcher_text(E):os.remove(B)
			except Exception:pass
		with open(A,'w',encoding='utf-8')as C:C.write(_LAUNCHER_CODE)
	except Exception:pass
	return A
_ORG_GENERATED={'main.py','source.py','rapport.txt','CRACK_BY_SATAN.txt','dossiers.txt','analyse.txt','strings.txt'}
def _link_file(src,dst):
	'Hardlink si possible, sinon copie. Retourne True si cree.';A=dst
	try:
		if os.path.exists(A):return False
		B=os.path.dirname(A)
		if B:os.makedirs(B,exist_ok=True)
		try:os.link(src,A)
		except Exception:shutil.copy2(src,A)
		return True
	except Exception:return False
def _mirror_tree(src,dst):
	A=src;B=0
	if not os.path.isdir(A):return 0
	for(C,H,G)in os.walk(A):
		D=os.path.relpath(C,A);E=dst if D=='.'else os.path.join(dst,D)
		try:os.makedirs(E,exist_ok=True)
		except Exception:continue
		for F in G:
			if _link_file(os.path.join(C,F),os.path.join(E,F)):B+=1
	return B
def _collect_sources(dest,skip_dirs):
	B=[]
	for(E,C,F)in os.walk(dest):
		C[:]=[A for A in C if A not in skip_dirs and A not in('_data','_build','__pycache__')]
		for A in F:
			if not A.lower().endswith('.py'):continue
			if A in _ORG_GENERATED:continue
			D=os.path.join(E,A)
			try:
				if os.path.getsize(D)==0:continue
			except OSError:continue
			B.append(D)
	return B
def _collect_disasm(dest):
	A=[];C=os.path.join(dest,'_disasm')
	for(D,F,E)in os.walk(C):
		for B in E:
			if B.lower().endswith('.dis.txt'):A.append(os.path.join(D,B))
	return A
def organize_output(dest,stem,kind=None):
	'Cree crack_<stem>/ (main.py) et source_<stem>/ + source.py.';I=stem;A=dest;I=I or'crack';D=os.path.join(A,'crack_'+I);B=os.path.join(A,'source_'+I);os.makedirs(D,exist_ok=True)
	for N in('_pyc','_data'):_mirror_tree(os.path.join(A,N),os.path.join(D,N))
	for J in os.listdir(A):
		C=os.path.join(A,J)
		if not os.path.isfile(C):continue
		if J in _ORG_GENERATED or J.lower().endswith('.txt'):continue
		_link_file(C,os.path.join(D,J))
	write_launcher(D)
	if os.path.isdir(B):shutil.rmtree(B,ignore_errors=True)
	os.makedirs(B,exist_ok=True);R={os.path.basename(D),os.path.basename(B)};F=[]
	for C in _collect_sources(A,R):
		E=os.path.relpath(C,A)
		try:
			with open(C,'r',encoding='utf-8',errors='replace')as M:G=M.read()
		except Exception:continue
		if not G.strip():continue
		K=E
		if K.startswith('_pyc'+os.sep):K=K[len('_pyc'+os.sep):]
		O=os.path.join(B,K)
		try:
			P=os.path.dirname(O)
			if P:os.makedirs(P,exist_ok=True)
			shutil.copy2(C,O)
		except Exception:pass
		F.append((E,G,'source'))
	S=set(os.path.splitext(os.path.basename(A))[0].lower()for(A,B,C)in F)
	for C in _collect_disasm(A):
		E=os.path.relpath(C,A);T=os.path.basename(E).replace('.dis.txt','').lower()
		if T in S:continue
		try:
			with open(C,'r',encoding='utf-8',errors='replace')as M:G=M.read()
		except Exception:continue
		Q='\n'.join(A if A.startswith('#')else'# '+A for A in G.splitlines())
		try:_write_text(os.path.join(B,os.path.basename(E).replace('.dis.txt','.dis.py')),Q)
		except Exception:pass
		F.append((E,Q,'disasm'))
	H=['"""','SATAN MAGIC - source reconstruite','cible : %s'%I,'fichiers : %d'%len(F),'"""','']
	for(E,G,V)in sorted(F,key=lambda item:item[0]):
		H.append('# '+'='*72);H.append('# FILE: '+E.replace('\\','/'));H.append('# '+'='*72);H.append(G)
		if not G.endswith('\n'):H.append('')
		H.append('')
	L=os.path.join(A,'source.py');_write_text(L,'\n'.join(H));_link_file(L,os.path.join(B,'source.py'));U=['SATAN MAGIC - resultat','='*24,'',"Dossier crack (lance l'app) :",'  %s'%D,'  -> python main.py','','Dossier source (modules .py) :','  %s'%B,'','Source complete (un seul fichier) :','  %s'%L,'','Extraction brute : _pyc / _data / _disasm / _strings','Rapport : rapport.txt','','Fichiers source recuperes : %d'%len(F)];_write_text(os.path.join(A,'dossiers.txt'),'\n'.join(U));_emit('  dossier crack : %s'%D);_emit('  dossier source : %s'%B);return{'crack':D,'source':B,'source_py':L,'files':len(F)}
def prune_stdlib(pyc_dir,report=None):
	'Supprime les modules stdlib/techniques extraits pour alleger le dossier.';E=report;C=pyc_dir;F=set(getattr(sys,'stdlib_module_names',()));B=0
	if not os.path.isdir(C):return 0
	for A in list(os.listdir(C)):
		D=os.path.join(C,A);G=A[:-4]if A.lower().endswith('.pyc')else os.path.splitext(A)[0]
		try:
			if os.path.isdir(D):
				if A in F or A in('_pyrepl','site-packages','dist-packages'):shutil.rmtree(D,ignore_errors=True);B+=1
			elif A.lower().endswith(('.pyc','.py')):
				if G in F or G.startswith(('pyi_','pyimod','pyiboot')):os.remove(D);B+=1
		except Exception:pass
	if E is not None and B:E.append('  nettoyage : %d entrees stdlib/techniques supprimees'%B)
	return B
def fix_packages(pyc_dir,report=None):
	'Reorganise : <pkg>.pyc -> <pkg>/__init__.pyc et cree les __init__ manquants.';G=report;F=pyc_dir;A=0
	if not os.path.isdir(F):return 0
	L={'_pyc','_data','_strings','asar','__pycache__'}
	for N in range(3):
		B=0
		for(H,M,O)in os.walk(F):
			for D in list(M):
				if D in L:continue
				C=os.path.join(H,D)
				for I in('.pyc','.py'):
					E=os.path.join(H,D+I);J=os.path.join(C,'__init__'+I)
					if os.path.isfile(E):
						try:
							if not os.path.exists(J):os.replace(E,J)
							else:os.remove(E)
							B+=1
						except Exception:pass
				try:K=any(A.endswith(('.py','.pyc'))for A in os.listdir(C))
				except Exception:K=False
				if K and not any(os.path.isfile(os.path.join(C,'__init__'+A))for A in('.py','.pyc')):
					try:open(os.path.join(C,'__init__.py'),'w').close();B+=1
					except Exception:pass
		A+=B
		if not B:break
	if G is not None and A:G.append('  reorganisation : %d deplacements/init corriges'%A)
	return A
def merge_native(folder,report=None):
	'Copie les extensions natives (.pyd/.dll/data) de _data dans _pyc\n    pour chaque package qui existe des deux cotes (cryptography, PIL, webview...).';I=report;H=folder;D=os.path.join(H,'_data');E=os.path.join(H,'_pyc')
	if not(os.path.isdir(D)and os.path.isdir(E)):return 0
	A=0
	try:N=os.listdir(D)
	except Exception:return 0
	for F in N:
		C=os.path.join(D,F);B=os.path.join(E,F);J=os.path.join(E,F+'.pyc')
		if not os.path.exists(B)and os.path.isdir(C)and os.path.isfile(J):
			try:os.makedirs(B);os.replace(J,os.path.join(B,'__init__.pyc'))
			except Exception:pass
		if not os.path.exists(B):continue
		if os.path.isdir(C):
			for(K,R,O)in os.walk(C):
				P=os.path.relpath(K,D);G=os.path.join(E,P)
				for L in O:
					Q=os.path.join(K,L);M=os.path.join(G,L)
					if os.path.exists(M):continue
					try:
						if not os.path.isdir(G):os.makedirs(G)
						shutil.copy2(Q,M);A+=1
					except Exception:pass
		elif os.path.isfile(C):
			try:
				if not os.path.exists(B):shutil.copy2(C,B);A+=1
			except Exception:pass
	if A:
		_emit('  natifs fusionnes : %d fichiers'%A)
		if I is not None:I.append('  natifs fusionnes : %d fichiers'%A)
	return A
def verify_dossier(dest,report=None):
	'Detecte les .pyc malformes (mauvais magic / vides) et les met en quarantaine.';C=report;E=os.path.join(dest,'_pyc')
	if not os.path.isdir(E):return 0
	F=set(PYC_MAGICS.values());F.add(PYC_MAGIC);B=[]
	for(I,N,J)in os.walk(E):
		for G in J:
			if not G.lower().endswith('.pyc'):continue
			A=os.path.join(I,G)
			try:
				if os.path.getsize(A)<17:B.append(A);continue
				with open(A,'rb')as K:
					if K.read(4)not in F:B.append(A)
			except Exception:B.append(A)
	if not B:
		_emit('  verification : dossier propre (0 fichier malforme)')
		if C is not None:C.append('  verification : dossier propre (0 fichier malforme)')
		return 0
	L=os.path.join(dest,'_quarantine');D=0
	for A in B:
		try:M=os.path.relpath(A,E);H=os.path.join(L,M);os.makedirs(os.path.dirname(H),exist_ok=True);os.replace(A,H);D+=1
		except Exception:pass
	if C is not None:C.append('  verification : %d .pyc malforme(s) -> _quarantine'%D)
	_emit('  verification : %d .pyc malforme(s) -> _quarantine'%D);return D
def clean_junk(dest):
	'Range les vieux .dis.txt hors de _pyc (dossier _disasm).';B=os.path.join(dest,'_pyc');F=os.path.join(dest,'_disasm');A=0
	if not os.path.isdir(B):return 0
	for(G,J,H)in os.walk(B):
		for C in H:
			if not C.lower().endswith('.dis.txt'):continue
			D=os.path.join(G,C);I=os.path.relpath(D,B);E=os.path.join(F,I)
			try:os.makedirs(os.path.dirname(E),exist_ok=True);os.replace(D,E);A+=1
			except Exception:pass
	if A:_emit('  rangement : %d .dis.txt -> _disasm'%A)
	return A
def finalize(dest,path,kind,report=None):
	'Assure un fichier lancable + main.py + dossiers crack/source.';F=kind;D=report;B=path;A=dest
	try:
		if F=='py':C=os.path.basename(B);G=os.path.join(A,'patched_'+C);I=_read(G)if os.path.isfile(G)else _read(B);_write(os.path.join(A,C),I)
		elif F=='pyc':
			C=os.path.basename(B);J=os.path.splitext(C)[0]
			if not os.path.isfile(os.path.join(A,J+'.py')):
				H=os.path.join(A,C)
				if not os.path.exists(H):_write(H,_read(B))
	except Exception:pass
	try:fix_packages(os.path.join(A,'_pyc'))
	except Exception:pass
	try:merge_native(A)
	except Exception:pass
	try:clean_junk(A)
	except Exception:pass
	try:verify_dossier(A)
	except Exception:pass
	_emit('  generation du main.py ...');K=write_launcher(A)
	try:
		E=organize_output(A,os.path.splitext(os.path.basename(B))[0],F)
		if D is not None and E:D.append('  dossier crack : %s'%E['crack']);D.append('  dossier source : %s'%E['source']);D.append('  source complete : %s'%E['source_py'])
	except Exception as L:_emit('  organisation : %s'%L)
	return K
def _prepare(path,out_dir):
	A=path
	if not os.path.exists(A):raise FileNotFoundError('introuvable : %s'%A)
	B=os.path.join(out_dir,os.path.splitext(os.path.basename(A))[0]);os.makedirs(B,exist_ok=True)
	try:_write_dependencies_inventory(B)
	except Exception:pass
	return B
def _read(path):
	with open(path,'rb')as A:return A.read()
def _write(path,data):
	A=path;os.makedirs(os.path.dirname(os.path.abspath(A))or'.',exist_ok=True)
	with open(A,'wb')as B:B.write(data)
	return A
def _pyz_items(toc):
	B=toc;C=[]
	if isinstance(B,dict):
		for(D,A)in B.items():C.append((str(D),A))
	elif isinstance(B,(list,tuple)):
		for E in B:
			if isinstance(E,(list,tuple))and len(E)==2:
				D,A=E
				if isinstance(A,(list,tuple))and len(A)>=3:C.append((str(D),A))
	return C
def _extract_pyz(data,pyc_dir,pyver=None,report=None):
	L=pyver;K=pyc_dir;E=report;B=data
	if B[:4]!=b'PYZ\x00':return 0
	try:
		G=int.from_bytes(B[8:12],'big')
		if G<12 or G>=len(B):return 0
		O=marshal.loads(B[G:])
	except Exception:return 0
	H=pyc_magic_for(L);M=0;A=0;P=os.path.join(os.path.dirname(K),'_marshal')
	for(Q,C)in _pyz_items(O):
		try:
			if not isinstance(C,(list,tuple))or len(C)<3:A+=1;continue
			T,F,I=int(C[0]),int(C[1]),int(C[2])
			if F<12 or I<=0 or F+I>len(B):A+=1;continue
			R=B[F:F+I];J=zlib.decompressobj();D=J.decompress(R,128*1024*1024+1)
			if len(D)>128*1024*1024 or J.unconsumed_tail:A+=1;continue
			D+=J.flush()
			if len(D)>128*1024*1024:A+=1;continue
			N=_safe_name(str(Q).replace('.','/')+'.pyc')
			if H is not None:_safe_archive_write(K,N,H+b'\x00'*12+D)
			else:S=os.path.splitext(N)[0]+'.marshal';_safe_archive_write(P,S,D)
			M+=1
		except Exception:A+=1;continue
	if E is not None and A:E.append('  PYZ : %d entree(s) ignoree(s) (format, chemin, taille ou compression).'%A)
	if E is not None and H is None:E.append('  PYZ : magic .pyc inconnu pour Python %s ; blobs marshal conserves sans faux en-tete.'%L)
	return M
def extract_pyinstaller(path,out_dir,blob,report=None):
	J=blob;D=report;K,L,E,F,T=_pyi_archive(J);M=_prepare(path,out_dir);N=os.path.join(M,'_pyc');V=os.path.join(M,'_data');W=os.path.join(M,'_marshal');os.makedirs(N,exist_ok=True);O=0;P=0;Q=0;B=0;R=pyc_magic_for(F)
	for A in L:
		if A.typ in('t','o'):continue
		try:
			G=K+int(A.offset);H=int(A.csize)
			if G<0 or H<0 or G+H>len(J):B+=1;continue
			if H>256*1024*1024:B+=1;continue
			C=J[G:G+H]
			if E is not None:C=bytes(A^E for A in C)
			if A.flag&1:
				S=zlib.decompressobj();I=S.decompress(C,256*1024*1024+1)
				if len(I)>256*1024*1024 or S.unconsumed_tail:B+=1;continue
				I+=S.flush()
				if len(I)>256*1024*1024:B+=1;continue
				C=I
			if A.typ=='z':P+=_extract_pyz(C,N,F,D)
			elif A.typ in('s','m','M'):
				U=A.name[:-4]if A.name.lower().endswith('.pyc')else A.name;X=_safe_name(U)+'.pyc'
				if R is not None:_safe_archive_write(N,X,R+b'\x00'*12+C)
				else:Y=os.path.splitext(_safe_name(U))[0]+'.marshal';_safe_archive_write(W,Y,C)
				O+=1
			elif A.typ in('b','x','d','Z','a'):_safe_archive_write(V,A.name,C);Q+=1
		except Exception:B+=1;continue
	if D is not None:
		D.append('  archive : base=%d  entrées=%d  pyver=%d  lib=%s'%(K,len(L),F,T.decode('ascii','replace')or'?'))
		if E is not None:D.append('  TOC obfusquée : clé XOR 0x%02x'%E)
		if R is None:D.append('  Python %s non mappe localement : blobs marshal conserves dans _marshal/.'%F)
		if B:D.append('  %d entree(s) ignoree(s) pour eviter une extraction invalide ou trop volumineuse.'%B)
	_emit('  extraction : %d modules, %d fichiers PYZ, %d data'%(O,P,Q));return{'written':O,'pyz':P,'data':Q,'base':K,'entries':L,'key':E,'pyver':F,'lib':T,'skipped':B}
def _patch_pyz(data,swaps=None,deep=False):
	"Patch les modules *à l'intérieur* d'une archive PYZ. Retourne (data, touched).";A=data;B=[]
	if A[:4]!=b'PYZ\x00':return A,B
	try:R=int.from_bytes(A[8:12],'big');L=marshal.loads(A[R:])
	except Exception:return A,B
	F=_pyz_items(L)
	if not F:return A,B
	M=[A[1]for(B,A)in F if A[1]>0];G=min(M)if M else 12;G=max(12,G);H=A[:G];D=bytearray();I=[]
	for(C,J)in F:
		S,N,T=J[0],J[1],J[2];E=A[N:N+T]
		if _module_root(C)not in VENDOR_ROOTS and(deep or HINT_RE.search(C)):
			try:K=zlib.decompress(E)
			except Exception:K=None
			if K is not None:
				U,O=_patch_payload(K,C,swaps,deep)
				if O:E=zlib.compress(U);B.append((C,O))
		I.append((C,(S,len(H)+len(D),len(E))));D+=E
	if not B:return A,B
	if isinstance(L,dict):P=dict(I)
	else:P=[(A,B)for(A,B)in I]
	V=marshal.dumps(P);Q=bytearray(H)+bytes(D)+V;Q[8:12]=struct.pack('!i',len(H)+len(D));return bytes(Q),B
def _flip_consts(code,names_re=None):
	D=names_re;A=code;B=list(A.co_consts);C=0;H=D is None or D.search(A.co_name)
	for(F,E)in enumerate(B):
		if E is False and H:B[F]=True;C+=1
		elif isinstance(E,types.CodeType):
			I,G=_flip_consts(E,D)
			if G:B[F]=I;C+=G
	if C:
		try:return A.replace(co_consts=tuple(B)),C
		except Exception:return A,0
	return A,0
def _text_swap_table(swaps=None,include_default=True):
	A=[]
	if include_default:A.extend(SWAPS)
	A.extend(swaps or[]);D=[]
	for(B,C)in A:
		if not B or not C or len(B)!=len(C):continue
		D.append((B,C))
	return D
def _swap_text(value,table):
	A=value
	for(C,D)in table:
		B=C.decode('latin-1','ignore');E=D.decode('latin-1','ignore')
		if B and B in A:A=A.replace(B,E)
	return A
def _code_is_license(code):
	A=code
	if LICENSE_RE.search(A.co_name):return True
	if A.co_name=='<module>':return any(LICENSE_RE.search(A)for A in A.co_names)
	return False
def _patch_code_object(code,table,flip_bools=True):
	'Patch recursif sur : chaines de licence + drapeaux False->True.';G=flip_bools;F=table;B=code;D=[];C=[];H=G and _code_is_license(B)
	for A in B.co_consts:
		if isinstance(A,types.CodeType):I,J=_patch_code_object(A,F,G);C.append(I);D.extend(J)
		elif isinstance(A,str):
			E=_swap_text(A,F)
			if E!=A:C.append(E);D.append("'%s' -> '%s'"%(A[:24],E[:24]))
			else:C.append(A)
		elif A is False and H:C.append(True);D.append('%s: False -> True'%B.co_name)
		else:C.append(A)
	if D:
		try:return B.replace(co_consts=tuple(C)),D
		except Exception:return B,[]
	return B,[]
def _patch_payload(raw,name,swaps=None,deep=False):
	B=[];A=raw
	if _module_root(name)in VENDOR_ROOTS:return A,B
	E=deep or bool(HINT_RE.search(name));D=_text_swap_table(swaps,include_default=E)
	if not D:return A,B
	try:
		F=marshal.loads(A)
		if isinstance(F,types.CodeType):
			I,G=_patch_code_object(F,D,flip_bools=E)
			if G:return marshal.dumps(I),G
	except Exception:pass
	for(C,H)in D:
		if C in A:J=A.count(C);A=A.replace(C,H);B.append('%s -> %s (x%d)'%(C.decode('latin-1'),H.decode('latin-1'),J))
	return A,B
def _rebuild(prefix,items,pyver,pylibname,key):
	'items = [(typ, name, data, usize, flag)]';E=key;D=pylibname;D=D or b'python3.dll';F=bytearray();G=bytearray()
	for(J,K,H,L,M)in items:N=len(F);F+=H;I=K.encode('ascii','replace')+b'\x00';G+=struct.pack('!iiii',18+len(I),N,len(H),L);G+=bytes([M&255,ord(J)])+I
	B=bytes(F);C=bytes(G)
	if E is not None:B=bytes(A^E for A in B);C=bytes(A^E for A in C)
	O=COOKIE_LEN+len(B)+len(C);A=bytearray(prefix);A+=B;A+=C;A+=PYI_MAGIC;A+=struct.pack('!iiii',O,len(B),len(C),pyver);A+=D.ljust(64,b'\x00')[:64];return bytes(A)
def patch_pyinstaller(path,blob,swaps=None,deep=False):
	J=swaps;G=blob;K,O,H,P,Q=_pyi_archive(G);L,F=[],[]
	for B in O:
		M=K+B.offset;C=G[M:M+B.csize]
		if H is not None:C=bytes(A^H for A in C)
		I=bool(B.flag&1);A=C
		if I:
			try:A=zlib.decompress(C)
			except Exception:A=None
		if A is not None and B.typ in('s','m','M'):
			D,E=_patch_payload(A,B.name,J,deep)
			if E:F.append((B.name,E))
			A=D
			if I:C=zlib.compress(A)
			else:C=A
		elif A is not None and B.typ=='z':
			D,E=_patch_pyz(A,J,deep)
			if E:F.extend(E);C=zlib.compress(D)if I else D;A=D
		L.append((B.typ,B.name,C,len(A)if A is not None else B.usize,B.flag))
	if not F:return None,[]
	R=_rebuild(G[:K],L,P,Q,H);S,T=os.path.splitext(path);N='%s_patched%s'%(S,T or'.bin');_write(N,R);return N,F
def _xdis_dump(pyc_path,dst):
	"Utilise pydisasm (xdis) pour les .pyc d'une autre version Python.";C=pyc_path;B=shutil.which('pydisasm')
	if not B:return False
	try:A=subprocess.run([B,C],capture_output=True,timeout=240,check=False)
	except(OSError,subprocess.SubprocessError):return False
	E=A.stdout.decode('utf-8','replace')if isinstance(A.stdout,bytes)else str(A.stdout or'');G=A.stderr.decode('utf-8','replace')if isinstance(A.stderr,bytes)else str(A.stderr or'');D=E.strip()
	if A.returncode!=0 or not D:return False
	F=['# SATAN MAGIC - RAPPORT XDIS (BYTECODE MULTI-VERSION)','# Fichier : %s'%os.path.abspath(C),'# Outil : %s'%B,'',D];_write_text(dst,'\\n'.join(F));return True
def _dis_dump(pyc_path,dst):
	'Produit un rapport bytecode riche, sans executer le code analyse.';B=dst;A=pyc_path
	try:
		F=_read(A);D=None;I=[]
		for J in(16,12,8):
			try:
				G=marshal.loads(F[J:])
				if isinstance(G,types.CodeType):D=G;break
			except Exception as K:I.append(str(K))
		if D is None:return _xdis_dump(A,B)
	except Exception:return _xdis_dump(A,B)
	C=['# SATAN MAGIC - RAPPORT BYTECODE','# Fichier : %s'%os.path.abspath(A),'# Taille : %d octets'%len(F),'# Python courant : %s'%sys.version.split()[0],'']
	def E(value,limit=500):
		B=limit
		try:A=repr(value)
		except Exception:A='<repr indisponible>'
		return A if len(A)<=B else A[:B]+'...'
	def H(co,depth=0,seen=None):
		I=depth;F=seen;A=co
		if F is None:F=set()
		B='  '*I
		if id(A)in F:C.append('%s# [code object deja visite]'%B);return
		F.add(id(A));C.extend(['%s# CODE OBJECT: %s'%(B,A.co_name),'%s# filename: %s'%(B,A.co_filename),'%s# firstlineno: %s'%(B,A.co_firstlineno),'%s# argcount/posonly/kwonly: %s/%s/%s'%(B,A.co_argcount,getattr(A,'co_posonlyargcount',0),A.co_kwonlyargcount),'%s# flags: %s'%(B,A.co_flags),'%s# names: %s'%(B,E(A.co_names)),'%s# varnames: %s'%(B,E(A.co_varnames)),'%s# freevars: %s'%(B,E(A.co_freevars)),'%s# cellvars: %s'%(B,E(A.co_cellvars)),'%s# stacksize: %s'%(B,A.co_stacksize),'%s# constants:'%B])
		for(J,D)in enumerate(A.co_consts):
			if isinstance(D,types.CodeType):C.append('%s#   [%d] <code %s>'%(B,J,D.co_name))
			else:C.append('%s#   [%d] %s'%(B,J,E(D)))
		C.append('%s# instructions:'%B)
		try:
			try:K=dis.get_instructions(A,show_caches=True)
			except TypeError:K=dis.get_instructions(A)
			for G in K:
				L='%s%6d  %-30s %s'%(B,G.offset,G.opname,G.argrepr)
				if G.starts_line is not None:L+='  [line %s]'%G.starts_line
				C.append(L)
			try:C.append('%s# exception table:'%B);C.append(dis.Bytecode(A).exception_entries.__repr__())
			except Exception:pass
		except Exception as M:C.append('%s# disassembly error: %s'%(B,M))
		C.append('')
		for D in A.co_consts:
			if isinstance(D,types.CodeType):H(D,I+1,F)
	H(D);_write_text(B,'\n'.join(C));return True
def _write_text(path,text):
	os.makedirs(os.path.dirname(os.path.abspath(path))or'.',exist_ok=True)
	with open(path,'w',encoding='utf-8',errors='replace',newline='')as A:A.write(text)
_TOOL_CACHE={}
def _pycdc_ok():
	if'pycdc'not in _TOOL_CACHE:
		A=False
		try:B=subprocess.run(['pycdc','--help'],capture_output=True,timeout=10);C=(B.stdout+B.stderr).decode('utf-8','replace').lower();A='decompile'in C and'usage: pycdc'in C
		except Exception:A=False
		_TOOL_CACHE['pycdc']=A
	return _TOOL_CACHE['pycdc']
def _decompiler_modules():
	'Retourne les decompilateurs Python installes, sans les importer trop tot.'
	if'mods'not in _TOOL_CACHE:
		A=[]
		for B in('decompyle3','uncompyle6'):
			try:
				if importlib.util.find_spec(B)is not None:A.append(B)
			except(ImportError,ValueError,ModuleNotFoundError):continue
		_TOOL_CACHE['mods']=A
	return list(_TOOL_CACHE['mods'])
def _valid_decompiled_source(text):
	A=text
	if not isinstance(A,str)or not A.strip():return False
	try:B=ast.parse(A,filename='<decompiled>');compile(B,'<decompiled>','exec',dont_inherit=True);return True
	except(SyntaxError,ValueError,TypeError,MemoryError):return False
def decompile(pyc_path,dst=None):
	'Essaie les moteurs disponibles, valide la sortie et evite les anciens resultats.';B=pyc_path;A=dst;A=A or(B[:-4]if B.lower().endswith('.pyc')else B)+'.py'
	try:L=_read(B)
	except OSError:return None
	if not _has_pyc_header(L)and not str(B).lower().endswith('.pyc'):return None
	os.makedirs(os.path.dirname(os.path.abspath(A))or'.',exist_ok=True)
	try:
		if os.path.isfile(A):os.remove(A)
	except OSError:pass
	if _pycdc_ok():
		try:
			D=subprocess.run(['pycdc',B],capture_output=True,timeout=180,check=False);C=D.stdout.decode('utf-8','replace')
			if D.returncode==0 and _valid_decompiled_source(C):_write_text(A,C);return A
		except(OSError,subprocess.SubprocessError,UnicodeError):pass
	for H in _decompiler_modules():
		M=H+'.main',H
		for N in M:
			try:
				O=importlib.import_module(N);I=getattr(O,'decompile_file',None)
				if not callable(I):continue
				with open(A,'w',encoding='utf-8',errors='replace',newline='')as E:I(B,E)
				with open(A,'r',encoding='utf-8',errors='replace')as E:C=E.read()
				if _valid_decompiled_source(C):return A
			except Exception:
				try:
					if os.path.isfile(A):os.remove(A)
				except OSError:pass
	for J in('decompyle3','uncompyle6'):
		F=shutil.which(J)
		if not F:continue
		G=A+'.'+J+'_'+os.urandom(3).hex();os.makedirs(G,exist_ok=True);P=[F,'-o',G,B],[F,B]
		for Q in P:
			try:D=subprocess.run(Q,capture_output=True,timeout=240,check=False)
			except(OSError,subprocess.SubprocessError):continue
			K=_collect_generated_python(G,os.path.splitext(os.path.basename(B))[0]+'.py')
			if D.returncode==0 and K:
				try:
					with open(K,'r',encoding='utf-8',errors='replace')as E:C=E.read()
					if _valid_decompiled_source(C):_write_text(A,C);return A
				except OSError:pass
			C=D.stdout.decode('utf-8','replace')
			if D.returncode==0 and _valid_decompiled_source(C):_write_text(A,C);return A
	try:
		if os.path.isfile(A):os.remove(A)
	except OSError:pass
	return None
def _dump_strings(pyc_path,pyc_dir,out_root):A=pyc_path;C=os.path.relpath(A,pyc_dir);B=os.path.join(out_root,os.path.splitext(C)[0]+'.txt');D=_read(A);_write_text(B,'\n'.join(A.decode('latin-1')for A in STRING_RE.findall(D)));return B
def interesting_pycs(paths,deep=False,limit=60):
	'Garde les modules qui sentent la licence (nom ou constantes).';D=getattr(sys,'stdlib_module_names',set());A=[]
	for B in paths:
		if len(A)>=limit:break
		C=os.path.basename(B).split('.')[0]
		if not deep and C in D:continue
		if HINT_RE.search(C):A.append(B);continue
		try:E=_read(B)
		except Exception:continue
		if any(HINT_RE.search(A.decode('latin-1'))for A in STRING_RE.findall(E)):A.append(B)
	return A
def _patch_pyc_file(pyc_path,swaps=None):
	A=pyc_path;B=_read(A);E,F=B[:16],B[16:];G,C=_patch_payload(F,os.path.basename(A),swaps,deep=True)
	if not C:return None,[]
	D=A[:-4]+'_patched.pyc'if A.lower().endswith('.pyc')else A+'_patched';_write(D,E+G);return D,C
def analyze_py(path,dest,patch=True,swaps=None,report=None):
	try:
		E=_decode_python_source(_read(path))
		if E is None:return["  [!] le fichier n'est pas une source Python valide."]
	except Exception as D:return['  [!] lecture impossible : %s'%D]
	A=[]
	try:C=ast.parse(E)
	except SyntaxError as D:return['  [!] syntaxe invalide : ligne %s : %s'%(D.lineno,D.msg)]
	O=sorted({A.names[0].name.split('.')[0]for A in ast.walk(C)if isinstance(A,ast.Import)}|{A.module.split('.')[0]for A in ast.walk(C)if isinstance(A,ast.ImportFrom)and A.module});H=[A.name for A in ast.walk(C)if isinstance(A,(ast.FunctionDef,ast.AsyncFunctionDef))];P=[A.name for A in ast.walk(C)if isinstance(A,ast.ClassDef)];I=[]
	for B in ast.walk(C):
		if isinstance(B,ast.Constant)and isinstance(B.value,str):
			if 3<=len(B.value)<=200:I.append(B.value)
	J=[A for A in I if HINT_RE.search(A)];K=[A.name for A in ast.walk(C)if isinstance(A,(ast.FunctionDef,ast.AsyncFunctionDef))and HINT_RE.search(A.name)];F=[]
	for B in ast.walk(C):
		if isinstance(B,ast.Assign)and isinstance(B.value,ast.Constant):
			for G in B.targets:
				if isinstance(G,ast.Name)and isinstance(B.value.value,bool):
					if HINT_RE.search(G.id):F.append((G.id,B.value.value))
	A.append('  imports : %s'%(', '.join(O[:20])or'-'));A.append('  classes : %s'%(', '.join(P[:20])or'-'));A.append('  fonctions : %d  (%s)'%(len(H),', '.join(H[:12])or'-'))
	if K:A.append('  fonctions sensibles : %s'%', '.join(sorted(set(K))[:15]))
	if J:
		A.append('  chaînes suspectes :')
		for Q in sorted(set(J))[:12]:A.append('    %r'%Q[:100])
	if F:
		A.append('  drapeaux :')
		for(R,S)in F[:12]:A.append('    %s = %s'%(R,S))
	L=os.path.join(dest,'analyse.txt');_write_text(L,'\n'.join(A));A.append('  analyse -> %s'%L)
	if patch:
		T,M=_patch_python_source(E)
		if M:N=os.path.join(dest,'patched_'+os.path.basename(path));_write_text(N,T);A.append('  PATCH : %s'%', '.join(M));A.append('  source patchée -> %s'%N)
		else:A.append('  PATCH : aucun motif.')
	return A
def _patch_python_source(src):
	C=src;B=[]
	try:F=ast.parse(C)
	except SyntaxError:return C,B
	def G(text):
		A=text
		for(C,D)in SWAPS:
			B,E=C.decode('latin-1'),D.decode('latin-1')
			if B in A:A=A.replace(B,E)
		return A
	for A in ast.walk(F):
		if isinstance(A,ast.Constant)and isinstance(A.value,str):
			D=G(A.value)
			if D!=A.value:A.value=D;B.append('chaine licence : %s'%D[:36])
		elif isinstance(A,ast.Assign)and isinstance(A.value,ast.Constant)and A.value.value is False:
			for E in A.targets:
				if isinstance(E,ast.Name)and LICENSE_RE.search(E.id):A.value.value=True;B.append('%s = False -> True'%E.id)
	if B:
		try:C=ast.unparse(F)
		except Exception:pass
	return C,B
def _asar_walk(node,path,blob,base,dest,counter):
	F=counter;E=base;D=blob
	for(G,A)in node.get('files',{}).items():
		if not isinstance(A,dict):continue
		if'files'in A:_asar_walk(A,path+[G],D,E,dest,F)
		elif'offset'in A:
			try:H=int(A['offset']);B=int(A.get('size',0))
			except Exception:continue
			C=E+H
			if C<E or B<0 or B>128*1024*1024 or C+B>len(D):continue
			I='/'.join(path+[G]);_safe_archive_write(dest,I,D[C:C+B],max_size=128*1024*1024);F[0]+=1
def extract_asar(blob,dest):
	B=blob
	for F in re.finditer(b'\\x04\\x00\\x00\\x00',B):
		A=F.start()
		try:
			C=int.from_bytes(B[A+4:A+8],'little')
			if not 10<C<50000000 or A+8+C>len(B):continue
			D=json.loads(B[A+8:A+8+C])
		except Exception:continue
		if not isinstance(D,dict)or'files'not in D:continue
		E=[0];_asar_walk(D,[],B,A+8+C,dest,E)
		if E[0]:return E[0],A
	return 0,-1
def repack_asar(src,out_path):
	F={};G=[];A=0
	for(J,O,K)in os.walk(src):
		for L in K:
			H=os.path.join(J,L);I=os.path.relpath(H,src).replace('\\','/').split('/');B=F
			for M in I[:-1]:B=B.setdefault(M,{'files':{}})['files']
			C=_read(H);B[I[-1]]={'size':len(C),'offset':str(A)};G.append(C);A+=len(C)
	D=json.dumps({'files':F},separators=(',',':')).encode('utf-8')
	with open(out_path,'wb')as E:
		E.write(struct.pack('<III',4,len(D),len(D)));E.write(D)
		for N in G:E.write(N)
	return A
def patch_asar_files(root,swaps=None):
	B=0
	for(H,J,I)in os.walk(root):
		for C in I:
			if not C.lower().endswith(('.js','.json','.html')):continue
			D=os.path.join(H,C);E=_read(D);A=E
			for(F,G)in list(SWAPS)+list(swaps or[]):
				if len(F)==len(G):A=A.replace(F,G)
			if A!=E:_write(D,A);B+=1
	return B
def carve_pe(blob,dest,report=None):
	D=dest;A=blob;F=0
	for I in re.finditer(b'PK\\x03\\x04',A):
		B=I.start();C=A.find(b'PK\x05\x06',B)
		if C<0:continue
		G=C+22+int.from_bytes(A[C+20:C+22],'little')
		if G>len(A):continue
		E=os.path.join(D,'archive_%x.zip'%B);_write(E,A[B:G])
		try:
			with zipfile.ZipFile(E)as J:H=os.path.join(D,'zip_%x'%B);os.makedirs(H,exist_ok=True);_safe_extract_zip(J,H)
			F+=1
		except Exception:
			try:os.remove(E)
			except OSError:pass
	K,L=extract_asar(A,os.path.join(D,'asar'));return F,K,L
_PE_MACHINES={332:'x86 (32 bits)',34404:'x86-64 (AMD64)',448:'ARM',452:'ARMv7',43620:'ARM64',512:'IA-64'}
def _pe_read_c_string(blob,offset,limit=260):
	B=blob;A=offset
	if A is None or A<0 or A>=len(B):return''
	D=min(len(B),A+max(1,limit));C=B.find(b'\x00',A,D)
	if C<0:C=D
	return B[A:C].decode('ascii','replace').strip()
def _pe_static_info(blob):
	'Lit les metadonnees PE sans charger ni executer le binaire.';I=blob
	if not isinstance(I,(bytes,bytearray))or len(I)<64 or I[:2]!=b'MZ':raise ValueError('signature DOS MZ absente ou fichier trop court')
	A=bytes(I);E=struct.unpack_from('<I',A,60)[0]
	if E<64 or E+24>len(A)or A[E:E+4]!=b'PE\x00\x00':raise ValueError('signature PE invalide')
	F=E+4;M,J=struct.unpack_from('<HH',A,F);g=struct.unpack_from('<I',A,F+4)[0];C=struct.unpack_from('<H',A,F+16)[0];S=struct.unpack_from('<H',A,F+18)[0];B=F+20
	if C<2 or B+C>len(A):raise ValueError('en-tete optionnel tronque')
	N=struct.unpack_from('<H',A,B)[0]
	if N==267:T,O=96,92;U='PE32'
	elif N==523:T,O=112,108;U='PE32+'
	else:raise ValueError('format PE optionnel inconnu (0x%04x)'%N)
	h=struct.unpack_from('<I',A,B+56)[0]if C>=60 else 0;P=struct.unpack_from('<I',A,B+60)[0]if C>=64 else 0;i=struct.unpack_from('<I',A,B+16)[0]if C>=20 else 0;j=struct.unpack_from('<I',A,B+O)[0]if C>=O+4 else 0;V=B+T;Q=[];W=B+C
	if J>4096 or W+J*40>len(A):raise ValueError('table des sections invalide')
	for G in range(J):D=W+G*40;K=A[D:D+8].split(b'\x00',1)[0].decode('ascii','replace');k,l,X,m=struct.unpack_from('<IIII',A,D+8);Q.append((K,l,max(k,X),m,X))
	def H(rva):
		B=rva
		if not B:return None
		if P and B<P and B<len(A):return B
		for(H,C,F,E,G)in Q:
			if C<=B<C+F:
				D=B-C
				if D>=G or E+D>=len(A):return None
				return E+D
		return None
	def Y(index):
		D=index
		if D>=j or V+D*8+8>B+C:return 0,0
		return struct.unpack_from('<II',A,V+D*8)
	Z=[];n,o=Y(1);a=H(n)
	if a is not None:
		p=min(512,max(1,o//20+1))
		for G in range(p):
			D=a+G*20
			if D+20>len(A):break
			b=struct.unpack_from('<IIIII',A,D)
			if not any(b):break
			R=H(b[3]);c=_pe_read_c_string(A,R,512)
			if c:Z.append(c)
	d=[];q,u=Y(0);L=H(q)
	if L is not None and L+40<=len(A):
		r=struct.unpack_from('<I',A,L+24)[0];s=struct.unpack_from('<I',A,L+32)[0];e=H(s)
		if e is not None:
			for G in range(min(r,4096)):
				f=e+G*4
				if f+4>len(A):break
				t=struct.unpack_from('<I',A,f)[0];R=H(t);K=_pe_read_c_string(A,R,512)
				if K:d.append(K)
	return{'machine':M,'architecture':_PE_MACHINES.get(M,'inconnue (0x%04x)'%M),'section_count':J,'timestamp':g,'characteristics':S,'is_dll':bool(S&8192),'format':U,'image_size':h,'headers_size':P,'entrypoint':i,'sections':Q,'imports':sorted(set(Z),key=str.lower),'exports':sorted(set(d),key=str.lower)}
_OPTIONAL_ANALYSIS_TOOLS=('PE parser','pefile','pefile'),('Multi-format binary parser','lief','lief'),('Native disassembler','capstone','capstone'),('Python bytecode compatibility','xdis','xdis'),('Python bytecode decompiler','decompyle3','decompyle3'),('Python bytecode decompiler','uncompyle6','uncompyle6'),('PyArmor CLI','pyarmor','pyarmor'),('PyArmor core natif','pyarmor.cli.core','pyarmor.cli.core'),('Python Minifier','python_minifier','python-minifier'),('PyInstaller','PyInstaller','pyinstaller')
def _optional_dependency_lines():
	"Inventorie les outils facultatifs dans l'environnement courant.";A=['  Outils/dependances facultatifs (environnement de SATAN MAGIC) :'];D=[]
	for(E,I,C)in _OPTIONAL_ANALYSIS_TOOLS:
		B=None
		try:B=importlib.metadata.version(C)
		except importlib.metadata.PackageNotFoundError:
			if C=='pyarmor':
				try:B=importlib.metadata.version('pyarmor.cli')
				except importlib.metadata.PackageNotFoundError:B=None
		except Exception:B=None
		F=False
		if not B:
			try:F=importlib.util.find_spec(I)is not None
			except(ImportError,ValueError,ModuleNotFoundError):F=False
		if B:A.append('    [OK] %s : %s'%(E,B))
		elif F:A.append('    [OK] %s : module detecte'%E)
		else:
			A.append('    [--] %s : absent'%E)
			if C=='pyarmor':D.append('pyarmor==9.2.7')
			elif C=='pyarmor.cli.core':continue
			else:D.append(C)
	if shutil.which('pycdc'):A.append('    [OK] pycdc : executable detecte')
	else:A.append('    [--] pycdc : executable absent (installation separee)')
	if shutil.which('pydisasm'):A.append('    [OK] pydisasm : commande xdis detectee')
	else:A.append('    [--] pydisasm : commande xdis absente')
	if D:
		G=[]
		for H in D:
			if H not in G:G.append(H)
		A.append('  Installation facultative avec le Python actif :');A.append('    "%s" -m pip install %s'%(sys.executable,' '.join(G)))
	A.append('  Note : xdis/pydisasm desassemble plusieurs versions ; decompyle3/uncompyle6 ne reconstruisent que les versions qu ils prennent en charge.');A.append('  Note : un .pyd est une extension native ; ces outils Python ne le transforment pas en source C/C++.');return A
def _write_dependencies_inventory(dest):
	"Ecrit l'etat des outils facultatifs dans chaque dossier de resultat.";A=os.path.join(dest,'dependencies.txt')
	try:_write_text(A,'\n'.join(_optional_dependency_lines()));return A
	except Exception:return None
def _inventory_native_extensions(root,report=None,max_files=1000):
	"Inventorie les .pyd extraits d'un bundle, sans charger les extensions.";G=max_files;F=report;E=root;A=[]
	for(O,I,P)in os.walk(E):
		I[:]=[A for A in I if A not in('__pycache__','.git')]
		for J in P:
			if not J.lower().endswith('.pyd'):continue
			H=os.path.join(O,J)
			if len(A)>=G:break
			try:
				K=os.path.getsize(H)
				if K<=0 or K>128*1024*1024:continue
				L=_read(H);M=_pe_static_info(L)
			except Exception:continue
			Q=sorted(set(re.findall(b'PyInit_([A-Za-z0-9_]{1,128})',L)));R=[A.decode('ascii','replace')for A in Q[:50]];A.append({'path':os.path.relpath(H,E),'architecture':M['architecture'],'imports':M['imports'],'modules':R})
		if len(A)>=G:break
	if not A:return 0,None
	B=['SATAN MAGIC - INVENTAIRE DES EXTENSIONS NATIVES (.pyd)','Racine : %s'%os.path.abspath(E),'Extensions valides : %d'%len(A),''];N=set()
	for C in A:B.append('[%s]'%C['path']);B.append('  Architecture : %s'%C['architecture']);B.append('  Initialisation Python : %s'%(', '.join(C['modules'])or'non reperee'));B.append('  DLL importees : %s'%(', '.join(C['imports'])or'aucune detectee'));N.update(C['imports']);B.append('')
	B.append('DLL importees uniques : %s'%(', '.join(sorted(N,key=str.lower))or'aucune'));B.append('Limite : rapport statique, aucune extension .pyd n a ete chargee ou executee.');D=os.path.join(E,'native_extensions.txt')
	try:_write_text(D,'\n'.join(B))
	except OSError:D=None
	if F is not None:
		F.append('  Extensions natives (.pyd) analysees : %d'%len(A))
		if D:F.append('  Inventaire natif -> %s'%D)
		if len(A)>=G:F.append('  Limite atteinte : maximum de %d fichiers .pyd.'%G)
	return len(A),D
def _inspect_pyd_extension(path,blob):
	"Rapport statique d'une extension .pyd : en-tetes et DLL importees uniquement.";A=['','  Inspection statique de l extension CPython (.pyd) :']
	try:B=_pe_static_info(blob)
	except(ValueError,struct.error,OverflowError)as M:return A+['    PE illisible : %s'%M]
	A.extend(['    Format : %s'%B['format'],'    Architecture : %s'%B['architecture'],'    DLL native : %s'%('oui'if B['is_dll']else'non confirme'),'    Sections : %d'%B['section_count'],'    Taille image : %s octets'%format(B['image_size'],','),'    Point d entree RVA : 0x%X'%B['entrypoint'],'    Timestamp PE : %s'%(time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime(B['timestamp']))if B['timestamp']else'non renseigne')]);N=os.path.basename(path);J=re.search('(?:\\.cp|cpython-)(3\\d{2})',N,re.I)
	if J:A.append('    ABI suggeree par le nom : CPython %s'%J.group(1))
	O=sorted(set(re.findall(b'PyInit_([A-Za-z0-9_]{1,128})',bytes(blob))));P=[A.decode('ascii','replace')for A in O[:100]];Q=[A for A in B['exports']if A.startswith('PyInit_')];K=sorted(set(P+Q));A.append('    Points d initialisation Python : %s'%(', '.join(K[:40])if K else'aucun symbole PyInit_ repere'));C=B['imports'];A.append('    DLL importees (%d) :'%len(C))
	if C:
		for D in C[:100]:A.append('      - %s'%D)
		if len(C)>100:A.append('      ... %d autres'%(len(C)-100))
	else:A.append('      aucune importation trouvee dans la table PE')
	F=[A for A in C if re.match('^python(?:\\d+)?\\.dll$',A,re.I)]
	if F:
		A.append('    Runtime Python requis : %s'%', '.join(F));G='python%d%d.dll'%(sys.version_info.major,sys.version_info.minor)
		if any(A.lower()==G.lower()for A in F):A.append('    Compatibilite de version : correspond au Python actif (%s)'%G)
		elif any(A.lower()=='python3.dll'for A in F):A.append('    Compatibilite de version : ABI stable python3.dll detectee (a confirmer)')
		else:A.append('    Compatibilite de version : runtime different du Python actif (%s)'%G)
	R=os.path.dirname(os.path.abspath(path));S={'kernel32.dll','user32.dll','advapi32.dll','ntdll.dll','shell32.dll','ole32.dll','oleaut32.dll','ws2_32.dll','bcrypt.dll','crypt32.dll','gdi32.dll','comdlg32.dll','secur32.dll','rpcrt4.dll','shlwapi.dll','combase.dll','msvcrt.dll','ucrtbase.dll','vcruntime140.dll','vcruntime140_1.dll','api-ms-win-core-file-l1-1-0.dll'};H=[];E=[R,sys.base_prefix,sys.exec_prefix,os.path.dirname(os.path.abspath(sys.executable)),os.path.join(sys.base_prefix,'DLLs'),os.path.join(sys.exec_prefix,'DLLs')]
	if os.name=='nt':
		I=os.environ.get('SystemRoot')or os.environ.get('WINDIR')
		if I:E.extend([os.path.join(I,'System32'),os.path.join(I,'SysWOW64')])
	E.extend([A for A in os.environ.get('PATH','').split(os.pathsep)if A]);E=list(dict.fromkeys(A for A in E if A and os.path.isdir(A)))
	for D in C:
		L=D.lower()
		if L in S or L.startswith(('api-ms-win-','ext-ms-win-')):continue
		if not any(os.path.isfile(os.path.join(A,D))for A in E):H.append(D)
	if H:A.append('    DLL tierces non trouvees a cote du .pyd/PATH : %s'%', '.join(H[:60]))
	else:A.append('    DLL tierces : aucune dependance locale manquante detectee (verification partielle)')
	A.append('    Sections PE : %s'%(', '.join(A or'<sans nom>'for(A,*B)in B['sections'][:30])or'aucune'));A.append('    Limite : ceci inspecte les metadonnees/imports natifs, pas le code C/C++ en source.');A.extend(_optional_dependency_lines());return A
def _pe_diag(blob):
	A=['','  Analyse du binaire :'];C=[(b'app.asar','app.asar (Electron)'),(b'PYZ-00.pyz','PYZ PyInstaller (ancien)'),(b'PYZ.pyz','PYZ PyInstaller (>= 6)'),(b'mscoree.dll','.NET'),(b'Nuitka','Nuitka'),(b'py2exe','py2exe'),(b'MEIPASS','bootloader PyInstaller'),(b'PK\x03\x04','archives ZIP')]
	for(D,E)in C:
		B=blob.count(D)
		if B:A.append('    %s : %d'%(E,B))
	return A
HUNT_SKIP_DIRS={'__pycache__','.git','node_modules','_strings','_disasm','sboms','dist-info','site-packages'}
def _hunt_skip(rel):
	B=rel.replace('\\','/').lower();A=B.split('/')
	if any(A in HUNT_SKIP_DIRS for A in A):return True
	if'.dist-info'in B or'sbom'in B or'cyclonedx'in B:return True
	D=A[-1]
	if D in('rapport.txt','crack_by_satan.txt','main.py','analyse.txt','strings.txt'):return True
	if A and A[0]in VENDOR_ROOTS:return True
	if A and A[0]=='_data'and len(A)>1:
		C=A[1].split('-')[0].split('.')[0]
		if C in VENDOR_ROOTS:return True
	if A and A[0]=='_pyc'and len(A)>1:
		C=A[1].split('.')[0]
		if C in VENDOR_ROOTS:return True
	return False
def hunt(root,max_hits=25,report=None):
	F=max_hits;D=root;A=[];H='.py','.pyc','.txt','.js','.json','.ts','.html'
	for(I,Q,J)in os.walk(D):
		for E in J:
			if not E.lower().endswith(H):continue
			B=os.path.join(I,E);K=os.path.relpath(B,D)
			if _hunt_skip(K):continue
			try:
				if os.path.getsize(B)>4000000:continue
			except OSError:continue
			if E.lower().endswith('.pyc'):
				L=E.split('.')[0]
				if L in getattr(sys,'stdlib_module_names',()):continue
				try:M=_read(B)
				except Exception:continue
				for N in STRING_RE.findall(M):
					G=N.decode('latin-1')
					if HUNT_RE.search(G):
						A.append((os.path.relpath(B,D),0,G[:110]))
						if len(A)>=F:return A
				continue
			try:
				with open(B,'r',encoding='utf-8',errors='ignore')as O:
					for(P,C)in enumerate(O,1):
						C=C.strip()
						if C and HUNT_RE.search(C):
							A.append((os.path.relpath(B,D),P,C[:110]))
							if len(A)>=F:return A
			except Exception:continue
	return A
def scan_dir(root,max_hits=200,report=None):
	A=root;B=[];C=hunt(A,max_hits)
	if not C:return['  Aucune piste trouvée dans %s'%A]
	B.append('  %d piste(s) dans %s'%(len(C),A))
	for(D,E,F)in C:B.append('    %s:%d  %s'%(D,E,F))
	return B
def write_marker(dest):A='CRACK BY SATAN\n'+'='*24+'\n\n'+'SATAN MAGIC V.%s\n'%VERSION+time.strftime('%Y-%m-%d %H:%M:%S')+'\n';_write_text(os.path.join(dest,'CRACK_BY_SATAN.txt'),A);_emit('  marqueur : CRACK BY SATAN')
def write_report(dest,lines):
	try:_write_text(os.path.join(dest,'rapport.txt'),'\n'.join(lines))
	except Exception:pass
def _has_signature(blob):
	'True/False si un binaire PE a un certificat Authenticode, None sinon.';A=blob
	try:
		if A[:2]!=b'MZ':return None
		B=int.from_bytes(A[60:64],'little')
		if A[B:B+4]!=b'PE\x00\x00':return None
		C=B+24;E=int.from_bytes(A[C:C+2],'little');D=C+(96 if E==267 else 112);F=int.from_bytes(A[D+4*8+4:D+4*8+8],'little');return F>0
	except Exception:return None
def _why_crackable(path,blob,kind):
	'Explique pourquoi la cible est crackable (protections, exposition).';C=blob;B=kind;F=['',"  == POURQUOI C'EST CRACKABLE =="];A=F.append
	if B=='pyinstaller':A('  . Archive PyInstaller non chiffree : PYZ + .pyc recuperables sans cle.');A('  . Bytecode Python en clair : desassemblable, souvent decompilable.')
	elif B=='pyc':A('  . .pyc direct : en-tete + bytecode lisibles.')
	elif B=='py':A('  . Source Python livre tel quel : tout est lisible.')
	elif B=='zip':A('  . ZIP non chiffre : contenu extrait sans mot de passe.')
	elif B=='pyd':A("  . Extension native CPython (.pyd) : inspection statique des imports et de l'ABI possible.");A("  . Le contenu natif n'est pas du bytecode .pyc ; aucune reconstruction .py fiable n'est garantie.")
	else:A('  . Binaire non protege : chaines et ressources lisibles.')
	J=C.lower();D=[]
	for(K,L)in((b'pyarmor','PyArmor'),(b'nuitka','Nuitka'),(b'py2exe','py2exe'),(b'themida','Themida'),(b'vmprotect','VMProtect'),(b'enigma','Enigma'),(b'upx!','UPX'),(b'obfuscat','obfuscation')):
		if K in J:D.append(L)
	if D:A('  . Protections reperees : %s (contournables, voir pistes).'%', '.join(sorted(set(D))))
	else:A('  . Aucune protection lourde (pas de PyArmor/Nuitka/Themida/VMProtect).')
	G=_has_signature(C)
	if G is False:A('  . Pas de signature Authenticode : binaire modifiable et redistribuable.')
	elif G is True:A('  . Signature Authenticode presente (a verifier apres patch).')
	try:E=[A.decode('latin-1')for A in STRING_RE.findall(C[:20000000])]
	except Exception:E=[]
	H={A for A in E if re.match('(?i)^https?://',A)};I={A for A in E if re.search('(?i)(pass(word|wd)?|api[_-]?key|secret|token|bearer)',A)}
	if H:A('  . %d URL/endpoints en clair.'%len(H))
	if I:A('  . %d chaine(s) sensible(s) en clair (mot de passe / cle / token).'%len(I))
	return F
def _why_crackable_detail(pycs,pyc_dir=None):
	F=pyc_dir;C=pycs;A=[]
	if not C:return A
	A.append('  . %d modules .pyc recuperes : desassemblage complet, decompilation selon version.'%len(C));D=set()
	for B in C:
		if F:
			try:E=os.path.relpath(B,F)
			except Exception:E=os.path.basename(B)
		else:E=os.path.basename(B)
		H=E.replace('\\','/').split('/')[0].split('.')[0].lower()
		if H in VENDOR_ROOTS:continue
		G=os.path.splitext(os.path.basename(B))[0]
		if LICENSE_RE.search(G):D.add(G)
	if D:A.append('  . Verifications de licence/activation cote client : %s'%', '.join(sorted(D)[:8]))
	return A
def _crack_impl(path,out_dir=None,patch=True,decompile_mods=True,strings=True,deep=False,max_hits=25,swaps=None,report=None,build=False,onefile=True,windowed=False,build_args=None):
	o=report;n=decompile_mods;d=max_hits;X=strings;R=patch;J=swaps;F=out_dir;C=path;F=F or OUT_DIR;os.makedirs(F,exist_ok=True);C=normalize_path(C);A=o if o is not None else[];A.append('  CRACK BY SATAN');_emit('  analyse : %s'%os.path.basename(str(C)))
	if build:
		e=find_entry(C)
		if e is None:A.append("  [!] aucun point d'entrée exploitable dans : %s"%C);A.append('      (attendu : main.py / app.py / un seul .py)');return'\n'.join(A)
		A.append('  Projet : %s'%e);p=build_from_python(e,F,onefile,windowed,build_args,A)
		if not p:return'\n'.join(A)
		C=p;A.append('')
	try:H=_read(C)
	except Exception as f:A.append('  [!] lecture impossible : %s'%f);return'\n'.join(A)
	E=_detect_blob(H,C);A.append('  Type : %s'%E);A.extend(_why_crackable(C,H,E));J=J or[]
	if E=='pyinstaller':
		B=_prepare(C,F);A.append("  Extraction de l'archive ...");g=extract_pyinstaller(C,F,H,A);A.append('  %d modules + %d fichiers PYZ + %d data -> %s'%(g['written'],g['pyz'],g['data'],B));_inventory_native_extensions(B,A);write_marker(B);G=os.path.join(B,'_pyc');prune_stdlib(G,A);fix_packages(G,A);S=[os.path.join(B,A)for(B,D,C)in os.walk(G)for A in C if A.endswith('.pyc')];A.extend(_why_crackable_detail(S,G));_emit('  modules .pyc : %d'%len(S))
		if n:
			q,Y=0,[]
			for(r,P)in enumerate(S,1):
				if decompile(P):q+=1
				else:Y.append(P)
				if r%25==0:_emit('  decompilation %d/%d'%(r,len(S)))
			A.append('  %d/%d modules décompilés'%(q,len(S)))
			if Y:
				s=interesting_pycs(Y,deep);A.append('  %d modules ciblés (sur %d non décompilés) : disasm + chaînes'%(len(s),len(Y)))
				for P in s:
					try:K=os.path.relpath(P,G)
					except Exception:K=os.path.basename(P)
					T=os.path.join(B,'_disasm',os.path.splitext(K)[0]+'.dis.txt');os.makedirs(os.path.dirname(T),exist_ok=True);_dis_dump(P,T);_dump_strings(P,G,os.path.join(B,'_strings'))
		if R:
			_emit('  patch des modules applicatifs ...')
			try:U,I=patch_pyinstaller(C,H,J,deep)
			except Exception as f:U,I=None,[];A.append('  [!] patch : %s'%f)
			if I:
				A.append('  PATCH sur %d module(s) :'%len(I))
				for(A7,Z)in I[:10]:A.append('    %s -> %s'%(A7,', '.join(Z)))
				A.append('  Exe patché : %s'%U)
			else:A.append('  PATCH : aucun motif, rien modifié.')
		L=hunt(B,d)
		if L:
			A.append('');A.append('  Pistes :')
			for(K,V,W)in L[:10]:A.append('    %s:%d  %s'%(K,V,W))
		finalize(B,C,E,A);write_report(B,A);return'\n'.join(A)
	if E=='pyz':B=_prepare(C,F);G=os.path.join(B,'_pyc');os.makedirs(G,exist_ok=True);A8=_extract_pyz(H,G,None,A);prune_stdlib(G,A);fix_packages(G,A);A.append('  %d modules extraits -> %s'%(A8,G));finalize(B,C,E,A);return'\n'.join(A)
	if E=='pyc':
		B=_prepare(C,F)
		if n:
			T=decompile(C,os.path.join(B,os.path.splitext(os.path.basename(C))[0]+'.py'))
			if T:A.append('  Décompilé : %s'%T)
			else:
				t=os.path.join(B,'disasm.txt')
				if _dis_dump(C,t):A.append('  Décompilation impossible (bytecode récent) -> %s'%t)
				else:A.append('  [!] bytecode illisible')
		if X:M=_read(C);N=os.path.join(B,'strings.txt');_write_text(N,'\n'.join(A.decode('latin-1')for A in STRING_RE.findall(M)));A.append('  chaînes -> %s'%N)
		if R:
			A9,Z=_patch_pyc_file(C,J)
			if Z:A.append('  PATCH : %s'%', '.join(Z));A.append('  .pyc patché : %s'%A9)
			else:A.append('  PATCH : aucun motif.')
		finalize(B,C,E,A);return'\n'.join(A)
	if E=='py':
		B=_prepare(C,F);A.extend(analyze_py(C,B,R,J,A))
		try:Q=_decode_python_source(_read(C))or'';Q=Q[:2000000]
		except Exception:Q=''
		a=_deobf_looks_loader(Q)
		if not a and Q:
			try:
				u=ast.parse(Q);v={}
				for D in ast.walk(u):
					if isinstance(D,ast.ImportFrom):
						for b in D.names:
							if b.name in{'b64decode','urlsafe_b64decode','b32decode','b16decode','b85decode','a85decode','unhexlify','a2b_hex','decompress'}:v[b.asname or b.name]=b.name
				h=[];i=[];w=0;x=False;y=False
				for D in ast.walk(u):
					if isinstance(D,ast.Call):
						if isinstance(D.func,ast.Name):h.append(v.get(D.func.id,D.func.id))
						elif isinstance(D.func,ast.Attribute):h.append(D.func.attr)
					elif isinstance(D,ast.Constant):
						if isinstance(D.value,str):
							j=re.sub('\\s+','',D.value)
							if len(j)>=24 and re.fullmatch('[A-Za-z0-9_+/=%-]+',j):i.append(len(j))
						elif type(D.value)is int and 0<=D.value<=255:w+=1
					elif isinstance(D,ast.BinOp)and isinstance(D.op,ast.BitXor):x=True
					elif isinstance(D,ast.Name)and D.id=='chr':y=True
				O=set(h);AA=bool(O&{'exec','eval','compile'});AB=bool(O&{'b64decode','urlsafe_b64decode','standard_b64decode','b32decode','b16decode','b85decode','a85decode','unhexlify','a2b_hex','fromhex','decompress','loads','decode'});AC=max(i,default=0)>=80 or sum(i)>=180;AD=('chr'in O or y)and bool(O&{'join','bytes','bytearray'});AE=x and bool(O&{'bytes','bytearray'});AF='getattr'in O and'__import__'in O;AG=w>=24 and bool(O&{'bytes','bytearray','chr'});a=bool(AA and(AB or AC or AD or AE or AF or AG))
			except(SyntaxError,ValueError,TypeError,RecursionError,MemoryError):a=False
		if a:
			A.append('  source potentiellement obfusquee -> analyse automatique ...')
			try:k=deobfuscate_file(C,B);A.append(k)
			except Exception as AH:k='';A.append('  [!] deobfuscation automatique interrompue : %s'%AH)
			l=os.path.join(B,os.path.splitext(os.path.basename(C))[0]+'_deobf.py')
			if os.path.isfile(l):
				try:m=_decode_python_source(_read(l))
				except Exception:m=None
				if m and m!=Q:A.append('  analyse de la source deobfusquee :');A.extend(analyze_py(l,B,R,J,A))
				elif k:A.append("  aucune couche differente de la source originale n'a ete validee.")
		if X:M=_read(C);N=os.path.join(B,'strings.txt');_write_text(N,'\n'.join(A.decode('latin-1')for A in STRING_RE.findall(M)));A.append('  chaînes -> %s'%N)
		finalize(B,C,E,A);return'\n'.join(A)
	if E=='zip':
		B=_prepare(C,F)
		with zipfile.ZipFile(C)as AI:AJ=_safe_extract_zip(AI,B);A.append('  %d entrées extraites en sécurité -> %s'%(AJ,B))
		write_marker(B)
		if R:
			I=0
			for(AK,_,AL)in os.walk(B):
				for z in AL:
					if z.lower().endswith(('.py','.js','.json')):
						A0=os.path.join(AK,z);M=_read(A0);c=M
						for(A1,A2)in list(SWAPS)+J:
							if len(A1)==len(A2):c=c.replace(A1,A2)
						if c!=M:_write(A0,c);I+=1
			if I:A.append('  PATCH : %d fichier(s).'%I)
		L=hunt(B,d)
		if L:
			A.append('');A.append('  Pistes :')
			for(K,V,W)in L[:10]:A.append('    %s:%d  %s'%(K,V,W))
		finalize(B,C,E,A);return'\n'.join(A)
	if E=='pyd':
		B=_prepare(C,F);A.extend(_inspect_pyd_extension(C,H))
		if X:A3=os.path.join(B,'native_strings.txt');_write_text(A3,'\n'.join(A.decode('latin-1')for A in STRING_RE.findall(H)));A.append('  Chaînes natives -> %s'%A3)
		AM=os.path.join(B,'dependencies.txt');A.append('  Inventaire des outils -> %s'%AM);AR=write_report(B,A);return'\n'.join(A)
	if E!='pe':A.append('  [!] fichier non reconnu : ni binaire PE, ni archive prise en charge, ni source Python valide.');return'\n'.join(A)
	B=_prepare(C,F);A.extend(_pe_diag(H));A.append('');A4,A5,AN=carve_pe(H,B)
	if A4:A.append('  %d ZIP extraite(s) -> zip_*/'%A4)
	if A5:
		A.append('  %d fichiers Electron -> asar/'%A5);write_marker(B)
		if R:
			I=patch_asar_files(os.path.join(B,'asar'),J)
			if I:A6=os.path.join(B,'_app.asar');repack_asar(os.path.join(B,'asar'),A6);AO,AP=os.path.splitext(C);U='%s_patched%s'%(AO,AP);AQ=H[:AN]+_read(A6);_write(U,AQ);A.append('  PATCH JS sur %d fichier(s)'%I);A.append('  Exe patché : %s'%U)
	if X:M=H;N=os.path.join(B,'strings.txt');_write_text(N,'\n'.join(A.decode('latin-1')for A in STRING_RE.findall(M)));A.append('  chaînes -> %s'%N)
	L=hunt(B,d)
	if L:
		A.append('');A.append('  Pistes :')
		for(K,V,W)in L[:10]:A.append('    %s:%d  %s'%(K,V,W))
	finalize(B,C,E,A);write_report(B,A);return'\n'.join(A)
def crack(path,out_dir=None,patch=True,decompile_mods=True,strings=True,deep=False,max_hits=25,swaps=None,report=None,build=False,onefile=True,windowed=False,build_args=None):
	'Wrapper : garantit un dossier reorganise + un main.py, meme si le crack plante.';L=build;K=report;J=swaps;I=max_hits;H=strings;G=decompile_mods;F=patch;C=path;A=out_dir;A=A or OUT_DIR
	if not L:
		try:
			D=normalize_path(C)
			if os.path.isfile(D):
				O=_detect_blob(_read(D),D)
				if O in('unknown','pyd'):return _crack_impl(C,out_dir=A,patch=F,decompile_mods=G,strings=H,deep=deep,max_hits=I,swaps=J,report=K,build=False)
			M=os.path.splitext(os.path.basename(D))[0];E=os.path.join(A,M);os.makedirs(E,exist_ok=True);write_launcher(E);organize_output(E,M)
		except Exception:pass
	try:return _crack_impl(C,out_dir=A,patch=F,decompile_mods=G,strings=H,deep=deep,max_hits=I,swaps=J,report=K,build=L,onefile=onefile,windowed=windowed,build_args=build_args)
	finally:
		try:
			P=normalize_path(C);B=os.path.join(A,os.path.splitext(os.path.basename(P))[0])
			if not os.path.isdir(B)and os.path.isdir(A):
				N=[os.path.join(A,B)for B in os.listdir(A)if os.path.isdir(os.path.join(A,B))and B!='_build']
				if N:B=max(N,key=os.path.getmtime)
			if os.path.isdir(B):
				try:fix_packages(os.path.join(B,'_pyc'))
				except Exception:pass
				try:merge_native(B)
				except Exception:pass
				try:clean_junk(B);verify_dossier(B)
				except Exception:pass
				try:write_launcher(B)
				except Exception:pass
				try:organize_output(B,os.path.basename(B))
				except Exception:pass
		except Exception:pass
ENTRY_NAMES='main.py','app.py','__main__.py','run.py','start.py'
def find_entry(path):
	'Trouve une vraie source Python sans imposer main.py ou app.py.';A=path;A=normalize_path(A)
	def C(candidate):
		A=candidate
		if not os.path.isfile(A)or not A.lower().endswith('.py'):return False
		try:return _decode_python_source(_read(A))is not None
		except OSError:return False
	if os.path.isfile(A):return A if C(A)else None
	if not os.path.isdir(A):return None
	for E in ENTRY_NAMES:
		B=os.path.join(A,E)
		if C(B):return B
	D=sorted(B for B in os.listdir(A)if B.lower().endswith('.py')and not B.startswith('_')and C(os.path.join(A,B)))
	if len(D)==1:return os.path.join(A,D[0])
	return None
def build_from_python(entry,out_dir,onefile=True,windowed=False,extra=None,report=None):
	"Compile un .py en binaire avec PyInstaller. Retourne le chemin de l'exe.";B=entry;A=report
	if importlib.util.find_spec('PyInstaller')is None:
		if A is not None:A.append('  [!] PyInstaller absent : python -m pip install pyinstaller')
		return None
	C=os.path.join(out_dir,'_build');os.makedirs(C,exist_ok=True);G=os.path.join(C,'dist');D=[PY,'-m','PyInstaller','--noconfirm','--clean','--log-level','WARN','--distpath',G,'--workpath',os.path.join(C,'build'),'--specpath',C,'--onefile'if onefile else'--onedir','--console'if not windowed else'--windowed'];D+=list(extra or[]);D.append(os.path.abspath(B))
	if A is not None:A.append('  build : %s'%' '.join(D[:1]+['-m','PyInstaller',B]))
	try:E=subprocess.run(D,capture_output=True,text=True,errors='replace',cwd=os.path.dirname(os.path.abspath(B))or'.',timeout=1800)
	except Exception as H:
		if A is not None:A.append('  [!] build interrompu : %s'%H)
		return None
	I=os.path.splitext(os.path.basename(B))[0];F=os.path.join(G,I+('.exe'if os.name=='nt'else''))
	if not os.path.exists(F):
		if A is not None:
			J=(E.stderr or E.stdout or'').strip().splitlines()[-6:];A.append('  [!] build échoué (code %s)'%E.returncode)
			for K in J:A.append('    %s'%K[:160])
		return None
	if A is not None:A.append('  build ok -> %s'%F)
	return F
def normalize_path(path):
	A=path;A=os.path.expandvars(os.path.expanduser(A.strip().strip('"').strip("'")))
	if not os.path.isabs(A)and not os.path.exists(A):
		B=os.path.join(BASE_DIR,A)
		if os.path.exists(B):return B
	return A
DEFAULT_CONFIG={'patch':True,'decompile':True,'strings':True,'deep':False,'build':False,'max_hits':25,'last_target':'','history':[],'theme':DEFAULT_THEME,'obfuscator':'internal','obfuscation_layers':2,'obfuscation_target_size':None}
def load_config():
	A=dict(DEFAULT_CONFIG)
	try:
		with open(CONFIG_FILE,encoding='utf-8')as B:A.update(json.load(B))
	except Exception:pass
	return A
def save_config(cfg):
	try:
		with open(CONFIG_FILE,'w',encoding='utf-8')as A:json.dump(cfg,A,indent=2,ensure_ascii=False)
	except Exception:pass
def _try_unwrap_all(data):
	A=data;B=[];C=A.strip()
	for E in(lambda x:base64.b64decode(x,validate=False),lambda x:base64.urlsafe_b64decode(x),lambda x:base64.b32decode(x),lambda x:base64.b16decode(x)):
		try:
			D=E(C)
			if D and D!=A:B.append(D)
		except Exception:pass
	for F in(15,-15,31):
		try:B.append(zlib.decompress(A,F))
		except Exception:pass
	if A[:3]==b'BZh':
		try:B.append(bz2.decompress(A))
		except Exception:pass
	try:B.append(lzma.decompress(A))
	except Exception:pass
	try:
		if re.fullmatch(b'(?:[0-9a-fA-F]{2}){8,}',C):B.append(binascii.unhexlify(C))
	except Exception:pass
	return B
def _normalize_obfuscator_engine(engine):
	A=str(engine or'internal').strip().lower()
	if A in('pyminifier','python_minifier','pythonminifier'):return'python-minifier'
	return A
def _obfuscator_status(engine):
	A=engine;A=_normalize_obfuscator_engine(A)
	if A=='internal':return True,'moteur interne SATAN MAGIC'
	if A=='pyarmor':
		B=False
		for C in('pyarmor','pyarmor.cli'):
			try:importlib.metadata.version(C);B=True;break
			except importlib.metadata.PackageNotFoundError:continue
			except Exception:continue
		return B,'PyArmor'
	if A=='python-minifier':
		try:B=importlib.util.find_spec('python_minifier')is not None
		except(ImportError,ValueError,ModuleNotFoundError):B=False
		return B,'Python Minifier'
	return False,'moteur inconnu'
def _collect_generated_python(root,preferred_name):
	'Retourne uniquement le script de sortie attendu, jamais un fichier runtime.';B=preferred_name;A=root;A=os.path.abspath(A);B=os.path.basename(B).lower();F=os.path.join(A,B)
	if os.path.isfile(F):return F
	C=[]
	for(G,D,I)in os.walk(A):
		D[:]=[A for A in D if A!='__pycache__'and not A.startswith('.pyarmor')]
		if'pyarmor_runtime'in os.path.basename(G).lower():D[:]=[];continue
		for E in I:
			if E.lower()!=B or E.lower()=='__init__.py':continue
			H=os.path.join(G,E)
			if os.path.isfile(H):C.append(H)
	return C[0]if len(C)==1 else None
def _pyarmor_install_command():return'"%s" -m pip install --upgrade --force-reinstall "pyarmor==9.2.7"'%sys.executable
def _pyarmor_distribution_version():
	for A in('pyarmor','pyarmor.cli'):
		try:return importlib.metadata.version(A)
		except importlib.metadata.PackageNotFoundError:continue
		except Exception:continue
	return None
def _pyarmor_command_prefixes(interpreter):
	'Construit les commandes PyArmor du même environnement Python uniquement.';A=[];B=[interpreter]
	if sys.version_info>=(3,11):B.append('-P')
	B.extend(['-m','pyarmor.cli']);A.append(B);C=[]
	try:import sysconfig as H;C.append(H.get_path('scripts'))
	except Exception:pass
	try:
		import site;D=site.getuserbase()
		if D:C.extend((os.path.join(D,'Scripts'),os.path.join(D,'bin')))
	except Exception:pass
	for E in C:
		if not E:continue
		for I in('pyarmor.exe','pyarmor')if os.name=='nt'else('pyarmor',):
			F=os.path.join(E,I)
			if os.path.isfile(F):
				G=[F]
				if G not in A:A.append(G)
	return A
def _minify_python_text(source,filename,level=2,rename_locals=None):
	'Transformation source prudente. Ne retire ni docstrings, ni assertions, ni annotations.';E=filename;C=rename_locals;A=level;import python_minifier as G
	try:A=max(1,min(6,int(A)))
	except(TypeError,ValueError):A=2
	if C is None:C=A>=2
	F=A>=2;D=A>=4;B=G.minify(source,filename=E,remove_annotations=False,remove_literal_statements=False,remove_pass=D,combine_imports=F,hoist_literals=False,rename_locals=C,rename_globals=False,remove_asserts=False,remove_debug=False,remove_explicit_return_none=D,remove_builtin_exception_brackets=D,constant_folding=False,prefer_single_line=F,remove_dead_branches=False)
	if not isinstance(B,str)or not B.strip():raise ValueError('Python Minifier a retourne un resultat vide')
	compile(B,E,'exec',dont_inherit=True);return B
def _runtime_import_from_pyarmor(source):
	'Repere le nom du paquet runtime precise attendu par le script genere.';C='^\\s*from\\s+([A-Za-z_]\\w*)\\s+import\\s+__pyarmor__','^\\s*import\\s+([A-Za-z_]\\w*)'
	for D in C:
		A=re.search(D,source,re.MULTILINE)
		if A:
			B=A.group(1)
			if'pyarmor_runtime'in B:return B
	return None
def _subprocess_text(value):
	A=value
	if A is None:return''
	if isinstance(A,bytes):return A.decode('utf-8','replace')
	return str(A)
def _obfuscate_with_pyarmor(path,out_dir):
	'Lance PyArmor 9.2.7 dans un espace isolé et vérifie script + runtime.';D=os.path.abspath(path);B=os.path.abspath(sys.executable)
	if not os.path.isfile(B):return None,'','Interpreteur Python introuvable : %s'%B
	h=os.urandom(4).hex();P=os.path.abspath(os.path.join(out_dir,'pyarmor',os.path.splitext(os.path.basename(path))[0]+'_'+h));J=os.path.join(P,'work');C=os.path.join(P,'dist');os.makedirs(J,exist_ok=False);os.makedirs(C,exist_ok=False);E=_pyarmor_distribution_version()
	if not E:return None,'','PyArmor est absent de cet environnement Python (%s). Installe-le avec : %s'%(B,_pyarmor_install_command())
	Q=re.match('^\\s*(\\d+)\\.(\\d+)\\.(\\d+)',E)
	if not Q:return None,'','Version PyArmor illisible dans les metadonnees : %s'%E
	R=tuple(int(A)for A in Q.groups())
	if R!=(9,2,7):return None,'','SATAN MAGIC attend PyArmor 9.2.7, mais %s est installe dans %s.\nInstallation : %s'%(E,B,_pyarmor_install_command())
	G=os.environ.copy();G['PYTHONUTF8']='1';G['PYTHONIOENCODING']='utf-8:replace';G.pop('PYTHONPATH',None);G.pop('PYTHONHOME',None);i=_pyarmor_command_prefixes(B);S=D;K='Pre-pass Python Minifier : non installe, ignore.'
	try:
		T=_decode_python_source(_read(D))
		if T is None:return None,'','La source Python est invalide avant le lancement de PyArmor.'
		try:j=_minify_python_text(T,D,level=2,rename_locals=False);U=os.path.join(J,os.path.basename(D));_write_text(U,j);S=U;K='Pre-pass Python Minifier : applique (profil conservateur).'
		except(ImportError,ModuleNotFoundError):pass
		except Exception as F:K='Pre-pass Python Minifier ignore : %s: %s'%(type(F).__name__,F)
	except OSError as F:return None,'','Lecture de la source impossible avant PyArmor : %s'%F
	def V(command,timeout):
		D=timeout
		try:B=subprocess.run(command,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=D,check=False,env=G,cwd=J);C='\n'.join(A for A in((B.stdout or'').strip(),(B.stderr or'').strip())if A).strip();return B.returncode,C,None
		except subprocess.TimeoutExpired as A:C='\n'.join(A for A in(_subprocess_text(A.stdout),_subprocess_text(A.stderr))if A).strip();return None,C,'delai depasse (%ss)'%D
		except(OSError,subprocess.SubprocessError)as A:return None,'','%s: %s'%(type(A).__name__,A)
	L=None;M='';W=[]
	for N in i:
		X,Y,Z=V(N+['--version'],45)
		if not Z and X==0:L=N;M=Y;break
		W.append('%s -> %s'%(subprocess.list2cmdline(N),(Z or Y or'code retour %s'%X)[-800:]))
	if L is None:H='\n'.join(W)or'aucune commande PyArmor disponible';return None,H,'Le CLI PyArmor 9.2.7 ne demarre pas avec le Python actif.\nInterpreteur : %s\nTentatives :\n%s\nInstallation : %s'%(B,H[-2400:],_pyarmor_install_command())
	a=re.search('(?<!\\d)(\\d+)\\.(\\d+)\\.(\\d+)(?!\\d)',M)
	if a:
		b=tuple(int(A)for A in a.groups())
		if b!=R:return None,M,'Version PyArmor incoherente : metadata=%s, CLI=%s. Reinstalle avec : %s'%(E,'.'.join(map(str,b)),_pyarmor_install_command())
	c=L+['gen','-O',C,S];d,A,e=V(c,900)
	if e or d!=0:H=e or A or'code retour %s'%d;return None,A,'PyArmor 9.2.7 a echoue.\nInterpreteur : %s\nCommande : %s\n%s'%(B,subprocess.list2cmdline(c),H[-2400:])
	I=_collect_generated_python(C,os.path.basename(D))
	if not I:
		try:f=', '.join(sorted(os.listdir(C))[:80])or'(vide)'
		except OSError:f='(dossier inaccessible)'
		return None,A,'PyArmor a termine mais le script de sortie attendu est absent ou ambigu.\nFichier attendu : %s\nDossier dist : %s\nContenu : %s\nLogs : %s'%(os.path.basename(D),C,f,A[-1600:])
	try:g=_decode_python_source(_read(I))
	except OSError as F:return None,A,'Lecture du fichier genere impossible : %s'%F
	if g is None:return None,A,'PyArmor a genere un fichier qui ne passe pas la validation syntaxique Python : %s'%I
	O=_runtime_import_from_pyarmor(g)
	if O:
		k=os.path.join(C,O)
		if not os.path.isdir(k):return None,A,'Le script obfusque a ete genere, mais son runtime est absent : %s\nDossier de sortie : %s\nLogs : %s'%(O,C,A[-1600:])
	l='\n'.join(A for A in('PyArmor %s'%E,K,A)if A).strip();return I,l,''
def _obfuscate_with_python_minifier(path,out_dir):
	'Minifie le source avec le moteur Python Minifier installé dans cet interpréteur.';A=path;C=os.path.abspath(A);D=os.path.join(out_dir,'python-minifier',os.path.splitext(os.path.basename(A))[0]+'_'+os.urandom(3).hex());os.makedirs(D,exist_ok=True);E=os.path.join(D,os.path.basename(A))
	try:import python_minifier as I
	except(ImportError,ModuleNotFoundError)as B:return None,'','Python Minifier n’est pas installe dans cet environnement. Installe-le avec : %s -m pip install --upgrade python-minifier'%sys.executable
	try:
		F=_decode_python_source(_read(C))
		if F is None:return None,'','Le fichier source ne contient pas une source Python valide.'
		G=_minify_python_text(F,C,level=4)
		if _decode_python_source(G.encode('utf-8'))is None:return None,'','Le resultat de Python Minifier ne passe pas la validation Python.'
		_write_text(E,G)
		try:H=importlib.metadata.version('python-minifier')
		except Exception:H=getattr(I,'__version__','installe')
		return E,'Python Minifier %s'%H,''
	except Exception as B:return None,'','Python Minifier a echoue : %s: %s'%(type(B).__name__,B)
def _parse_target_size(value):
	'Convertit 500ko / 5mo / 512000 en octets, sans accepter de valeur illimitee.';A=value
	if A is None or A=='':return None
	if isinstance(A,int):B=A
	else:
		D=str(A).strip().lower().replace(' ','').replace(',','.');C=re.fullmatch('(\\d+(?:\\.\\d+)?)(b|o|ko|kio|kb|kib|mo|mio|mb|mib)?',D)
		if not C:raise ValueError('taille invalide : %r (exemples : 500ko, 1mo, 5mo)'%A)
		E=float(C.group(1));F=C.group(2)or'b';G={'b':1,'o':1,'ko':1024,'kio':1024,'kb':1024,'kib':1024,'mo':1024**2,'mio':1024**2,'mb':1024**2,'mib':1024**2}[F];B=int(E*G)
	if B<1:raise ValueError('la taille cible doit etre positive')
	if B>64*1024*1024:raise ValueError('la taille cible est limitee a 64 Mio')
	return B
def _format_file_size(size):
	A=size;A=int(A)
	if A>=1024*1024:return'%.2f Mio'%(A/float(1024*1024))
	if A>=1024:return'%.1f Kio'%(A/1024.)
	return'%d octets'%A
def _pad_python_file_to_size(file_path,target_size):
	"Ajuste la taille d'un .py avec des commentaires ASCII inertes; ne tronque jamais.";I=target_size;D=file_path
	if I is None:return{'size':os.path.getsize(D),'padding':0,'status':'non demande'}
	G=_parse_target_size(I);H=_read(D)
	if _decode_python_source(H)is None:raise ValueError('le fichier genere n est pas une source Python valide')
	B=len(H)
	if B>=G:return{'size':B,'padding':0,'status':'sortie deja superieure a la cible'}
	A=G-B
	if A==1:return{'size':B,'padding':0,'status':'ecart trop petit pour ajouter un commentaire'}
	C=[]
	while A>4096:C.append(4096);A-=4096
	if A==1:
		if not C:return{'size':B,'padding':0,'status':'ecart trop petit pour ajouter un commentaire'}
		C[-1]-=1;A=2
	C.append(A);J=b''.join(b'\n#'+b'X'*(A-2)for A in C);E=H+J
	if len(E)!=G:raise AssertionError('erreur interne de calcul de padding')
	if _decode_python_source(E)is None:raise ValueError('le padding a rendu le fichier Python invalide; sortie originale conservee')
	F=D+'.satanmagic-tmp'
	try:_write(F,E);os.replace(F,D)
	finally:
		try:
			if os.path.exists(F):os.remove(F)
		except OSError:pass
	return{'size':len(E),'padding':len(J),'status':'taille cible atteinte'}
def _target_size_summary(info):
	A=info
	if not A:return''
	return'  taille finale : %s (padding : %s; %s)'%(_format_file_size(A['size']),_format_file_size(A['padding']),A['status'])
def _verify_internal_obfuscation_roundtrip(generated_data,expected_data,max_depth=8):
	"Verifie statiquement que le format interne permet de retrouver la source.\n\n    Aucun loader genere n'est execute. Les candidats sont evalues avec AST et\n    les decodeurs limites du deobfuscateur SATAN MAGIC.\n    ";B=expected_data
	if len(B)>32*1024*1024:return None,'verification statique ignoree (source > 32 Mio)'
	try:
		import hashlib as L;C=[(bytes(generated_data),0)];E=set();F=0
		while C and F<256:
			A,G=C.pop(0)
			if A==B:return True,'source originale retrouvee exactement'
			if G>=max_depth or not A or len(A)>64*1024*1024:continue
			H=L.sha256(A).digest()
			if H in E:continue
			E.add(H);F+=1;I=_decode_python_source(A)
			if I is None:continue
			for D in _deobf_satanmagic_payloads(I)[:32]:
				J=D.encode('utf-8')if isinstance(D,str)else bytes(D)
				if J==B:return True,'source originale retrouvee exactement'
				C.append((J,G+1))
		return False,'la source originale ne peut pas etre recuperee exactement depuis le wrapper genere'
	except Exception as K:return False,'verification interne impossible : %s: %s'%(type(K).__name__,K)
def _obfuscate_internal_source(path,out_dir,layers=2):
	'Protection source locale sans payload Base64/XOR ni loader exec.';C=path;D=os.path.abspath(C);J=os.path.splitext(os.path.basename(C))[0];G=os.path.join(out_dir,'satanmagic-local',J+'_'+os.urandom(3).hex());os.makedirs(G,exist_ok=True);B=os.path.join(G,os.path.basename(C))
	try:E=max(1,min(6,int(layers or 2)))
	except(TypeError,ValueError):E=2
	try:
		F=_decode_python_source(_read(D))
		if F is None:return None,'','La source Python est invalide.'
		try:A=_minify_python_text(F,D,level=E);H='Python Minifier + validation AST (profil %d/6)'%E
		except(ImportError,ModuleNotFoundError):
			K=ast.parse(F,filename=D,type_comments=True);A=ast.unparse(K)
			if not A.endswith('\n'):A+='\n'
			H='AST standard-library (Python Minifier absent; noms conserves)'
		compile(A,B,'exec',dont_inherit=True);ast.parse(A,filename=B,type_comments=True);_write_text(B,A);return B,H,''
	except Exception as I:return None,'','Obfuscateur local : %s: %s'%(type(I).__name__,I)
def obfuscate_file(path,out_dir=None,layers=2,engine='internal',target_size=None):
	F=target_size;E=out_dir;D=engine;B=path;B=normalize_path(B)
	if not os.path.isfile(B):return'  [!] fichier introuvable : %s'%B
	try:K=_read(B)
	except OSError as C:return'  [!] lecture impossible : %s'%C
	if _decode_python_source(K)is None:return"  [!] le fichier n'est pas une source Python valide : %s"%B
	try:F=_parse_target_size(F)
	except ValueError as C:return'  [!] taille cible invalide : %s'%C
	D=_normalize_obfuscator_engine(D);L,O=_obfuscator_status(D)
	if not L:
		if D=='pyarmor':return'  [!] PyArmor absent de %s. Installation : %s'%(sys.executable,_pyarmor_install_command())
		if D=='python-minifier':return"  [!] Python Minifier n'est pas installe. Installe-le dans cet environnement pour l'utiliser."
		return"  [!] moteur d'obfuscation inconnu : %s"%D
	E=E or OUT_DIR;os.makedirs(E,exist_ok=True);P=os.path.splitext(os.path.basename(B))[0]
	if D=='pyarmor':
		A,J,I=_obfuscate_with_pyarmor(B,E)
		if not A:return"  [!] PyArmor n'a pas produit de fichier exploitable.\n  %s"%(I or'Aucun detail fourni.')
		try:G=_pad_python_file_to_size(A,F)
		except Exception as C:return'  [!] sortie PyArmor creee mais ajustement de taille impossible : %s\n  sortie : %s'%(C,A)
		H=(J or'').strip()
		if len(H)>1600:H=H[-1600:]
		return'  OBFUSCATION PYARMOR\n  source : %s\n  sortie : %s\n%s\n%s'%(B,A,_target_size_summary(G),H)
	if D=='python-minifier':
		A,J,I=_obfuscate_with_python_minifier(B,E)
		if not A:return"  [!] Python Minifier n'a pas produit de fichier Python valide.\n  %s"%(I or'Aucun detail fourni.')
		try:G=_pad_python_file_to_size(A,F)
		except Exception as C:return'  [!] sortie Minifier creee mais ajustement de taille impossible : %s\n  sortie : %s'%(C,A)
		return'  PYTHON MINIFIER\n  source : %s\n  sortie : %s\n%s'%(B,A,_target_size_summary(G))
	A,M,N=_obfuscate_internal_source(B,E,layers=layers)
	if not A:return'  [!] obfuscateur local impossible : %s'%(N or'aucun detail')
	try:G=_pad_python_file_to_size(A,F)
	except Exception as C:
		try:os.remove(A)
		except OSError:pass
		return'  [!] impossible d appliquer la taille cible : %s'%C
	return'  OBFUSCATION SATAN MAGIC LOCALE\n  methode : %s\n  source : %s\n  sortie : %s\n  verification : syntaxe + AST valides\n%s'%(M,B,A,_target_size_summary(G))
def _deobf_b64_variants(s):
	A=[]
	if isinstance(s,str):D=s.encode('latin-1','ignore')
	elif isinstance(s,(bytes,bytearray)):D=bytes(s)
	else:return A
	if not D or len(D)>4000000:return A
	B=b''.join(D.split())
	if len(B)<8 or not re.fullmatch(b'[A-Za-z0-9+/=_-]+',B):return A
	F=b'='*((4-len(B)%4)%4)
	for E in(base64.b64decode,base64.urlsafe_b64decode):
		try:
			C=E(B+F)
			if C:A.append(C)
		except Exception:pass
	for E in(base64.b32decode,base64.b16decode,base64.b85decode,base64.a85decode):
		try:
			C=E(B)
			if C:A.append(C)
		except Exception:pass
	return A
def _deobf_bytes_variants(blob):
	'Essaie les formats de compression courants avec une limite de sortie.';B=blob;E=[]
	if not isinstance(B,(bytes,bytearray))or not B:return E
	B=bytes(B);D=64*1024*1024
	for F in(15,-15,31,47):
		try:
			C=zlib.decompressobj(F);A=C.decompress(B,D+1)
			if A and len(A)<=D and not C.unconsumed_tail and C.eof:E.append(A)
		except Exception:pass
	if B[:3]==b'BZh':
		try:
			C=bz2.BZ2Decompressor();A=C.decompress(B,max_length=D+1)
			if A and len(A)<=D and C.eof:E.append(A)
		except Exception:pass
	if B[:6]==b'\xfd7zXZ\x00'or B[:2]==b']\x00':
		try:
			C=lzma.LZMADecompressor();A=C.decompress(B,max_length=D+1)
			if A and len(A)<=D and C.eof:E.append(A)
		except Exception:pass
	return E
def _deobf_is_source(blob):return _decode_python_source(blob)
def _deobf_looks_loader(text):
	A=text.lower();C='b64decode','b32decode','b16decode','b85decode','a85decode','fromhex','unhexlify','a2b_hex','decompress','codecs.decode','marshal.loads','rot13','rot_13','zlib.','lzma.','bz2.';B=any(B in A for B in C);D=any(B in A for B in('exec(','eval(','compile('))
	if B and(D or'marshal'in A):return True
	return bool(re.search('[\'\\"][A-Za-z0-9_+/=-]{120,}[\'\\"]',text))and B
def _deobf_is_zlib(head):A=head;return len(A)>=2 and A[0]&15==8 and(A[0]<<8|A[1])%31==0
def _deobf_xor_variants(blob):
	A=blob;B=[]
	if not isinstance(A,(bytes,bytearray))or not A:return B
	A=bytes(A)
	if len(A)>3000000:return B
	F=A[:4096]
	for E in range(1,256):
		C=bytes(A^E for A in F);D=C[:8];G=_deobf_is_zlib(D)or D[:2]==b'\x1f\x8b'or D[:3]==b'BZh'or D[:6]==b'\xfd7zXZ\x00'or D[:4]==b'PK\x03\x04'or b'import 'in C[:512]or b'exec('in C[:512]or b'def 'in C[:512]or b'from 'in C[:512]
		if G:
			B.append(bytes(A^E for A in A))
			if len(B)>=8:break
	return B
def _deobf_pyc_variants(blob):
	A=blob;B=[]
	if not isinstance(A,(bytes,bytearray))or len(A)<17:return B
	A=bytes(A);C=set(PYC_MAGICS.values());C.add(PYC_MAGIC)
	if A[:4]not in C:return B
	try:E=marshal.loads(A[16:])
	except Exception:return B
	try:D=io.StringIO();dis.dis(E,file=D);B.append(D.getvalue())
	except Exception:pass
	return B
class _DeobfEval:
	"Evaluateur AST strictement statique; aucune instruction cible n'est executee.";MAX_ITEMS=200000;MAX_BYTES=32*1024*1024;MAX_DEPTH=80;MODULE_PREFIX='__satanmagic_static_module__:'
	def __init__(A,env=None):A.env=env if env is not None else{};A.aliases={}
	@staticmethod
	def _bounded(value):
		A=value
		if isinstance(A,(bytes,bytearray,str)):return len(A)<=_DeobfEval.MAX_BYTES
		if isinstance(A,(list,tuple,set,dict)):return len(A)<=_DeobfEval.MAX_ITEMS
		return True
	@staticmethod
	def _as_bytes(value):
		A=value
		if isinstance(A,str):
			try:return A.encode('latin-1')
			except UnicodeEncodeError:return A.encode('utf-8')
		if isinstance(A,(bytes,bytearray)):return bytes(A)
		if isinstance(A,(list,tuple))and all(type(A)is int and 0<=A<=255 for A in A):return bytes(A)
		return None
	@staticmethod
	def _as_text(value):
		A=value
		if isinstance(A,str):return A
		if isinstance(A,(bytes,bytearray)):return bytes(A).decode('latin-1','replace')
		return None
	def bind_imports(C,tree):
		for B in ast.walk(tree):
			if isinstance(B,ast.Import):
				for A in B.names:D=A.name.split('.')[0];C.aliases[A.asname or D]=A.name if A.asname else D
			elif isinstance(B,ast.ImportFrom)and B.module:
				for A in B.names:
					if A.name!='*':C.aliases[A.asname or A.name]=B.module+'.'+A.name
	def ev(A,node):
		try:B=A._ev(node,0);return B if A._bounded(B)else None
		except Exception:return None
	def _ev(E,node,depth):
		F=depth;A=node
		if A is None or F>E.MAX_DEPTH:return None
		if isinstance(A,ast.Constant):
			D=A.value
			if isinstance(D,(str,bytes,int,bool,float))and not isinstance(D,complex):return D if E._bounded(D)else None
			return None
		if isinstance(A,ast.Name):return E.env.get(A.id)
		if isinstance(A,(ast.List,ast.Tuple,ast.Set)):
			G=[E._ev(A,F+1)for A in A.elts]
			if any(A is None for A in G):return None
			if isinstance(A,ast.Tuple):return tuple(G)
			if isinstance(A,ast.Set):
				try:return set(G)
				except TypeError:return None
			return G
		if isinstance(A,ast.Dict):
			M={}
			for(W,X)in zip(A.keys,A.values):
				Q=E._ev(W,F+1);D=E._ev(X,F+1)
				if Q is None or D is None:return None
				try:M[Q]=D
				except TypeError:return None
				if len(M)>E.MAX_ITEMS:return None
			return M
		if isinstance(A,ast.BinOp):
			C=E._ev(A.left,F+1);B=E._ev(A.right,F+1)
			if C is None or B is None:return None
			try:
				if isinstance(A.op,ast.Add):
					if type(C)is not type(B)or not isinstance(C,(str,bytes,bytearray,list,tuple)):return None
					N=E.MAX_BYTES if isinstance(C,(str,bytes,bytearray))else E.MAX_ITEMS
					if len(C)+len(B)>N:return None
					D=C+B
				elif isinstance(A.op,ast.Mult):
					if isinstance(C,(str,bytes,bytearray,list,tuple))and type(B)is int:K,L=C,B
					elif isinstance(B,(str,bytes,bytearray,list,tuple))and type(C)is int:K,L=B,C
					else:return None
					N=E.MAX_BYTES if isinstance(K,(str,bytes,bytearray))else E.MAX_ITEMS
					if abs(L)>E.MAX_ITEMS or len(K)*abs(L)>N:return None
					D=K*L
				elif isinstance(A.op,ast.BitXor)and type(C)is int and type(B)is int:D=C^B
				elif isinstance(A.op,ast.BitAnd)and type(C)is int and type(B)is int:D=C&B
				elif isinstance(A.op,ast.BitOr)and type(C)is int and type(B)is int:D=C|B
				elif isinstance(A.op,ast.LShift)and type(C)is int and type(B)is int and 0<=B<=4096:D=C<<B
				elif isinstance(A.op,ast.RShift)and type(C)is int and type(B)is int and 0<=B<=4096:D=C>>B
				elif isinstance(A.op,ast.FloorDiv)and type(C)in(int,float)and type(B)in(int,float)and B:D=C//B
				elif isinstance(A.op,ast.Mod)and isinstance(C,(str,bytes))and isinstance(B,(str,bytes,tuple,dict)):D=C%B
				else:return None
				return D if E._bounded(D)else None
			except Exception:return None
		if isinstance(A,ast.UnaryOp):
			D=E._ev(A.operand,F+1)
			try:
				if isinstance(A.op,ast.USub)and type(D)in(int,float):return-D
				if isinstance(A.op,ast.UAdd)and type(D)in(int,float):return+D
				if isinstance(A.op,ast.Invert)and type(D)is int:return~D
				if isinstance(A.op,ast.Not):return not D
			except Exception:return None
			return None
		if isinstance(A,ast.BoolOp):
			G=[E._ev(A,F+1)for A in A.values]
			if any(A is None for A in G):return None
			if isinstance(A.op,ast.And):return all(G)
			if isinstance(A.op,ast.Or):return next((A for A in G if A),G[-1]if G else None)
		if isinstance(A,ast.Compare):
			C=E._ev(A.left,F+1)
			if C is None:return None
			for(H,Y)in zip(A.ops,A.comparators):
				B=E._ev(Y,F+1)
				if B is None:return None
				try:
					if isinstance(H,ast.Eq):I=C==B
					elif isinstance(H,ast.NotEq):I=C!=B
					elif isinstance(H,ast.Lt):I=C<B
					elif isinstance(H,ast.LtE):I=C<=B
					elif isinstance(H,ast.Gt):I=C>B
					elif isinstance(H,ast.GtE):I=C>=B
					elif isinstance(H,ast.In):I=C in B
					elif isinstance(H,ast.NotIn):I=C not in B
					elif isinstance(H,ast.Is):I=C is B
					elif isinstance(H,ast.IsNot):I=C is not B
					else:return None
				except Exception:return None
				if not I:return False
				C=B
			return True
		if isinstance(A,ast.IfExp):
			R=E._ev(A.test,F+1)
			if R is None:return None
			return E._ev(A.body if R else A.orelse,F+1)
		if isinstance(A,ast.Subscript):
			O=E._ev(A.value,F+1)
			if not isinstance(O,(str,bytes,bytearray,list,tuple)):return None
			J=A.slice
			try:
				if isinstance(J,ast.Slice):Z=E._ev(J.lower,F+1)if J.lower is not None else None;a=E._ev(J.upper,F+1)if J.upper is not None else None;b=E._ev(J.step,F+1)if J.step is not None else None;return O[slice(Z,a,b)]
				S=E._ev(J,F+1);return O[S]if type(S)is int else None
			except Exception:return None
		if isinstance(A,ast.JoinedStr):
			T=[];U=0
			for D in A.values:
				if isinstance(D,ast.Constant):P=str(D.value)
				elif isinstance(D,ast.FormattedValue):
					V=E._ev(D.value,F+1)
					if V is None:return None
					P=str(V)
				else:return None
				U+=len(P)
				if U>E.MAX_BYTES:return None
				T.append(P)
			return''.join(T)
		if isinstance(A,(ast.GeneratorExp,ast.ListComp,ast.SetComp)):return E._comprehension(A,F)
		if isinstance(A,ast.Call):return E._call(A,F)
		return None
	def _comprehension(A,node,depth):
		F=depth;B=node
		if not B.generators or len(B.generators)>3:return None
		C=[];G=0;D=[False];I={};E={}
		def M(target,value):
			C=target
			if isinstance(C,ast.Name):
				B=C.id
				if B not in E:E[B]=B in A.env;I[B]=A.env.get(B)
				A.env[B]=value;return True
			return False
		def K(level):
			H=level;nonlocal G
			if D[0]or len(C)>=A.MAX_ITEMS:return
			if H>=len(B.generators):
				E=A._ev(B.elt,F+1)
				if E is None:D[0]=True;return
				if isinstance(E,(str,bytes,bytearray)):
					G+=len(E)
					if G>A.MAX_BYTES:D[0]=True;return
				C.append(E);return
			I=B.generators[H];J=A._ev(I.iter,F+1)
			if not isinstance(J,(str,bytes,bytearray,list,tuple,range)):return
			if len(J)>A.MAX_ITEMS:return
			for N in J:
				if not M(I.target,N):return
				L=[A._ev(B,F+1)for B in I.ifs]
				if any(A is None for A in L):D[0]=True;return
				if all(bool(A)for A in L):K(H+1)
				if D[0]or len(C)>=A.MAX_ITEMS:return
		try:K(0)
		finally:
			for(H,J)in E.items():
				if J:A.env[H]=I[H]
				else:A.env.pop(H,None)
		if D[0]or len(C)>A.MAX_ITEMS:return None
		if isinstance(B,ast.SetComp):
			try:return set(C)
			except TypeError:return None
		return C
	def _module_of(B,node,depth):
		D=depth;A=node
		if isinstance(A,ast.Name):
			E=B.aliases.get(A.id)
			if E:return E
			C=B.env.get(A.id)
			if isinstance(C,str)and C.startswith(B.MODULE_PREFIX):return C[len(B.MODULE_PREFIX):]
			return A.id
		if isinstance(A,ast.Attribute):F=B._module_of(A.value,D+1);return F+'.'+A.attr if F else A.attr
		if isinstance(A,ast.Call)and isinstance(A.func,ast.Name)and A.func.id=='__import__'and A.args:
			C=B._ev(A.args[0],D+1)
			if isinstance(C,str):return C
		return None
	def _call(B,node,depth):
		O=node;M=depth;F=O.func;C=None;I=None;H=None
		if isinstance(F,ast.Name):
			P=B.aliases.get(F.id,F.id)
			if'.'in P:I,C=P.rsplit('.',1)
			else:C=P
		elif isinstance(F,ast.Attribute):C=F.attr;I=B._module_of(F.value,M+1);H=B._ev(F.value,M+1)
		elif isinstance(F,ast.Call)and isinstance(F.func,ast.Name)and F.func.id=='getattr'and len(F.args)>=2:
			S=B._ev(F.args[0],M+1);Z=B._ev(F.args[1],M+1)
			if isinstance(S,str)and S.startswith(B.MODULE_PREFIX)and isinstance(Z,str):P=S[len(B.MODULE_PREFIX):]+'.'+Z;I,C=P.rsplit('.',1)
		A=[B._ev(A,M+1)for A in O.args]
		if any(A is None for A in A):
			if not(C in('exec','eval','compile')and A):pass
		a={A.arg:B._ev(A.value,M+1)for A in O.keywords if A.arg}
		if any(A is None for A in a.values()):a={}
		def T(value):return B._as_bytes(value)
		def Q(func,data):
			try:A=func(data);return A if isinstance(A,(bytes,bytearray,str))and B._bounded(A)else None
			except Exception:return None
		U=A[0]if A else None;E=T(U)
		if C in('b64decode','urlsafe_b64decode','standard_b64decode','a2b_base64'):
			if E is None:return None
			E=b''.join(E.split());b=b'='*((4-len(E)%4)%4);g=T(A[1])if len(A)>1 else None
			try:
				if C=='urlsafe_b64decode':return Q(base64.urlsafe_b64decode,E+b)
				return Q(lambda value:base64.b64decode(value,altchars=g),E+b)
			except Exception:return None
		if C=='b32decode'and E is not None:c=b''.join(E.split());return Q(base64.b32decode,c+b'='*((8-len(c)%8)%8))
		if C=='b16decode'and E is not None:return Q(base64.b16decode,E.upper())
		if C in('b85decode','a85decode')and E is not None:h=base64.b85decode if C=='b85decode'else base64.a85decode;return Q(h,E)
		if C in('unhexlify','a2b_hex')and E is not None:
			try:return binascii.unhexlify(re.sub(b'\\s+',b'',E))
			except Exception:return None
		if C=='fromhex'and(I in(None,'bytes','bytearray')or isinstance(H,(bytes,bytearray))):
			V=B._as_text(U if U is not None else H)
			if V is not None and len(V)<=B.MAX_BYTES*2:
				try:D=bytes.fromhex(V);return D if B._bounded(D)else None
				except Exception:return None
		if C=='decompress'and I in('zlib','bz2','lzma','gzip')and E is not None:
			try:
				i=A[1]if len(A)>1 and type(A[1])is int else 31 if I=='gzip'else 15
				if I in('zlib','gzip'):
					J=zlib.decompressobj(i);N=J.decompress(E,B.MAX_BYTES+1)
					if len(N)>B.MAX_BYTES or J.unconsumed_tail or not J.eof:return None
				elif I=='bz2':
					J=bz2.BZ2Decompressor();N=J.decompress(E,max_length=B.MAX_BYTES+1)
					if len(N)>B.MAX_BYTES or not J.eof:return None
				else:
					J=lzma.LZMADecompressor();N=J.decompress(E,max_length=B.MAX_BYTES+1)
					if len(N)>B.MAX_BYTES or not J.eof:return None
				return N
			except Exception:return None
		if C=='decode'and I=='codecs':
			D=A[0]if A else None;K=A[1]if len(A)>1 else None
			if isinstance(D,(str,bytes,bytearray))and isinstance(K,str):
				try:G=codecs.decode(D,K);return G if B._bounded(G)else None
				except Exception:return None
		if C=='decode'and isinstance(F,ast.Attribute)and isinstance(H,(bytes,bytearray)):
			K=A[0]if A and isinstance(A[0],str)else'utf-8';W=A[1]if len(A)>1 and isinstance(A[1],str)else'strict'
			try:G=bytes(H).decode(K,W);return G if B._bounded(G)else None
			except Exception:return None
		if C=='encode'and isinstance(F,ast.Attribute)and isinstance(H,str):
			K=A[0]if A and isinstance(A[0],str)else'utf-8';W=A[1]if len(A)>1 and isinstance(A[1],str)else'strict'
			try:G=H.encode(K,W);return G if B._bounded(G)else None
			except Exception:return None
		if C in('replace','strip','lstrip','rstrip','split','rsplit')and isinstance(F,ast.Attribute):
			if isinstance(H,(str,bytes)):
				try:G=getattr(H,C)(*A);return G if B._bounded(G)else None
				except Exception:return None
		if C=='join'and isinstance(F,ast.Attribute):
			R=A[0]if A else None
			if isinstance(H,(str,bytes))and isinstance(R,(list,tuple)):
				try:
					if len(R)>B.MAX_ITEMS:return None
					if isinstance(H,str):
						L=[A if isinstance(A,str)else bytes(A).decode('latin-1')for A in R];X=max(0,len(L)-1)*len(H)+sum(len(A)for A in L)
						if X>B.MAX_BYTES:return None
						G=H.join(L)
					else:
						L=[A if isinstance(A,bytes)else str(A).encode('latin-1','ignore')for A in R];X=max(0,len(L)-1)*len(H)+sum(len(A)for A in L)
						if X>B.MAX_BYTES:return None
						G=H.join(L)
					return G
				except Exception:return None
		if C=='chr'and A and type(A[0])is int:
			try:return chr(A[0])
			except Exception:return None
		if C=='ord'and A:D=B._as_text(A[0]);return ord(D[0])if D else None
		if C in('bytes','bytearray')and A:
			D=A[0]
			if isinstance(D,str):
				K=A[1]if len(A)>1 and isinstance(A[1],str)else'utf-8'
				try:return D.encode(K)
				except Exception:return None
			if type(D)is int and 0<=D<=B.MAX_BYTES:return bytes(D)if C=='bytes'else bytearray(D)
			d=T(D);return d if d is not None else None
		if C=='str'and A:
			D=A[0]
			if isinstance(D,(bytes,bytearray)):return bytes(D).decode('latin-1','replace')
			return str(D)if isinstance(D,(int,float,bool,str))else None
		if C=='int'and A:
			try:return int(A[0],A[1])if len(A)>1 and type(A[1])is int else int(A[0])
			except Exception:return None
		if C=='range'and A and all(type(A)is int for A in A[:3]):
			try:Y=range(*A[:3])if len(A)<=3 else None;return list(Y)if Y is not None and len(Y)<=B.MAX_ITEMS else None
			except Exception:return None
		if C=='map'and len(A)>=2 and isinstance(O.args[0],ast.Name):
			e=O.args[0].id;f=A[1]
			if e in('chr','ord')and isinstance(f,(list,tuple,bytes,bytearray,str)):
				try:j=chr if e=='chr'else ord;G=[j(A)for A in f];return G if len(G)<=B.MAX_ITEMS else None
				except Exception:return None
		if C=='__import__'and A and isinstance(A[0],str):
			if A[0]in('base64','binascii','codecs','zlib','gzip','bz2','lzma'):return B.MODULE_PREFIX+A[0]
			return None
		if C=='getattr'and len(A)>=2 and isinstance(A[0],str)and A[0].startswith(B.MODULE_PREFIX)and isinstance(A[1],str):return A[0][len(B.MODULE_PREFIX):]+'.'+A[1]
		if C=='loads'and I=='marshal'and E is not None and len(E)<=B.MAX_BYTES:
			try:D=marshal.loads(E);return D if isinstance(D,types.CodeType)else None
			except Exception:return None
		if C in('compile','exec','eval'):return A[0]if A else None
		return None
def _deobf_static_payloads(text):
	'Extrait les charges utiles evaluables par AST sans executer le programme.';E=text;D=[]
	if not isinstance(E,str)or len(E)>8*1024*1024:return D
	try:G=ast.parse(E)
	except Exception:return D
	F={};C=_DeobfEval(F);C.bind_imports(G)
	def H(value):
		A=value
		if isinstance(A,bytearray):A=bytes(A)
		if isinstance(A,types.CodeType):
			try:
				B=marshal.dumps(A)
				if 8<=len(B)<=C.MAX_BYTES:D.append(B)
			except Exception:pass
		elif isinstance(A,(str,bytes))and 8<=len(A)<=C.MAX_BYTES:D.append(A)
		elif isinstance(A,(list,tuple))and A and len(A)<=C.MAX_ITEMS:
			if all(type(A)is int and 0<=A<=255 for A in A):
				try:D.append(bytes(A))
				except Exception:pass
	def L(node):
		A=node;D=None;G=[]
		if isinstance(A,ast.Assign):D=A.value;G=A.targets
		elif isinstance(A,ast.AnnAssign)and A.value is not None:D=A.value;G=[A.target]
		elif isinstance(A,ast.NamedExpr):D=A.value;G=[A.target]
		if D is None:return
		B=C.ev(D)
		if B is None or not C._bounded(B):return
		for E in G:
			if isinstance(E,ast.Name):F[E.id]=B
			elif isinstance(E,(ast.Tuple,ast.List))and isinstance(B,(tuple,list))and len(E.elts)==len(B):
				for(H,I)in zip(E.elts,B):
					if isinstance(H,ast.Name):F[H.id]=I
	for O in range(6):
		for B in ast.walk(G):
			if isinstance(B,(ast.Assign,ast.AnnAssign,ast.NamedExpr)):L(B)
	for B in ast.walk(G):
		if isinstance(B,ast.Call):H(C.ev(B))
		elif isinstance(B,ast.Constant)and isinstance(B.value,(str,bytes)):
			A=B.value
			if len(A)>=32:H(A)
	for A in F.values():H(A)
	I=[];J=set();import hashlib as M
	for A in D:
		N=A.encode('utf-8','replace')if isinstance(A,str)else bytes(A);K=M.sha256(N).digest()
		if K not in J:J.add(K);I.append(A)
		if len(I)>=512:break
	return I
def _deobf_literal_payloads(text):
	A=[]
	for B in re.finditer('(?:b|rb|br)?[\'"]([A-Za-z0-9_+/=%\\-\\r\\n]{20,})[\'"]',text):A.extend(_deobf_b64_variants(B.group(1)))
	for B in re.finditer('(?i)(?:fromhex|unhexlify|a2b_hex)\\(\\s*(?:b|rb|br)?[\'"]([0-9a-fA-F\\s]{20,})[\'"]',text):
		try:A.append(binascii.unhexlify(re.sub('\\s+','',B.group(1)).encode('ascii')))
		except Exception:pass
	return A
def _deobf_rot13_payloads(text):
	A=[];B=text.lower()
	if'rot13'not in B and'rot_13'not in B:return A
	for E in re.finditer('[\'"]([^\'"]{8,})[\'"]',text):
		C=E.group(1)
		try:D=codecs.decode(C,'rot13')
		except Exception:continue
		if D!=C:A.append(D)
	return A
def _deobf_satanmagic_payloads(text):
	'Extrait uniquement les sources recuperees depuis le format interne connu.';A=text
	if not isinstance(A,str):return[]
	E='SATANMAGIC-OBF-V2'in A or'SATAN MAGIC protected by @satan'in A or'CRACKMAGIC-OBF-V2'in A or'CRACK MAGIC protected by @satan'in A
	if not E:return[]
	B=[]
	for C in _deobf_static_payloads(A):
		D=_decode_python_source(C)
		if D is not None and not _deobf_is_trivial_expression_source(D):
			B.append(C)
			if len(B)>=8:break
	return B
def _deobf_pyc_constant_payloads(blob):
	"Recupere les constantes statiques d'un .pyc ou blob marshal compatible."
	if not isinstance(blob,(bytes,bytearray)):return[]
	B=bytes(blob);C=[0]
	if _has_pyc_header(B):C=[16,12,8]
	A=None
	for H in C:
		try:
			D=marshal.loads(B[H:])
			if isinstance(D,types.CodeType):A=D;break
		except Exception:continue
	if A is None:return[]
	E=[];F=set()
	def G(co,depth=0):
		B=depth
		if B>80 or id(co)in F:return
		F.add(id(co))
		for A in co.co_consts:
			if isinstance(A,types.CodeType):G(A,B+1)
			elif isinstance(A,(str,bytes))and 8<=len(A)<=32*1024*1024:E.append(A)
	G(A);return E[:512]
def _deobf_marshaled_code(blob):
	'Indique si un blob brut est un code object marshal du Python courant.';A=blob
	if not isinstance(A,(bytes,bytearray))or not A or len(A)>32*1024*1024:return False
	try:return isinstance(marshal.loads(bytes(A)),types.CodeType)
	except Exception:return False
def _deobf_is_trivial_expression_source(text):
	'Reconnaît les faux positifs qui sont seulement un identifiant/constante.\n\n    Une chaîne Base64 sans guillemets peut être syntaxiquement un Name Python.\n    Elle doit rester candidate à un décodage, pas être prise pour le code final.\n    '
	try:A=ast.parse(text)
	except Exception:return False
	if len(A.body)!=1 or not isinstance(A.body[0],ast.Expr):return False
	return isinstance(A.body[0].value,(ast.Name,ast.Constant))
def _deobf_source_metrics(text):
	try:B=ast.parse(text);A=list(ast.walk(B));compile(B,'<satanmagic-recovered>','exec',dont_inherit=True)
	except Exception:return None
	C=sum(isinstance(A,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef,ast.Import,ast.ImportFrom))for A in A);D=sum(isinstance(A,ast.stmt)for A in A);E=sum(bool(A.strip())for A in text.splitlines());F=sum(isinstance(A,ast.Call)and isinstance(A.func,ast.Name)and A.func.id in('exec','eval','compile')for A in A);G=sum(isinstance(A,(ast.Import,ast.ImportFrom))for A in A);H=sum(isinstance(A,(ast.FunctionDef,ast.AsyncFunctionDef))for A in A);I=sum(isinstance(A,ast.ClassDef)for A in A);return{'nodes':len(A),'structure':C,'statements':D,'lines':E,'dynamic_calls':F,'imports':G,'functions':H,'classes':I}
def deobfuscate_file(path,out_dir=None):
	"Analyse et extrait des couches Python statiquement; n'execute jamais la cible.";E=out_dir;A=path;A=normalize_path(A)
	if not os.path.isfile(A):return'  [!] fichier introuvable : %s'%A
	try:K=_read(A)
	except Exception as Q:return'  [!] lecture impossible : %s'%Q
	if len(K)>128*1024*1024:return"  [!] fichier trop volumineux pour l'analyse statique (limite 128 Mio)."
	E=E or OUT_DIR;os.makedirs(E,exist_ok=True);B=os.path.splitext(os.path.basename(A))[0];d=__import__('hashlib').sha256(K).hexdigest();G=[];Y=[]
	if _has_pyc_header(K)or A.lower().endswith('.pyc'):
		e=os.path.join(E,B+'_deobf.py');R=decompile(A,e);S=False
		if R and os.path.isfile(R):
			try:T=_read(R);S=_decode_python_source(T)is not None
			except OSError as Q:G.append('Source decompilee illisible : %s'%Q);T=None
			if S:K=T;G.append('Bytecode : source reconstruite; analyse multicouche activee.');_emit('  bytecode : source reconstruite; poursuite de l analyse des couches Python')
			else:G.append('Le decompilateur a produit une source invalide; analyse statique du blob original poursuivie.')
		else:G.append('Aucun decompilateur n a reconstruit le bytecode; recherche statique des constantes et charges integrees poursuivie.')
		if not S:
			Z=os.path.join(E,B+'_disasm.txt')
			if _dis_dump(A,Z):Y.append(Z)
	import hashlib as a;L=set();C=[];H=list(Y)
	for f in glob.glob(os.path.join(E,B+'_layer[0-9][0-9].py')):
		try:os.remove(f)
		except OSError:pass
	M={'items':0,'bytes':0};g=2500;h=24;i=128*1024*1024
	def U(text,depth):
		A=text
		if not isinstance(A,str)or not A.strip():return
		if len(A)>32*1024*1024:return
		B=_deobf_source_metrics(A)
		if B is None:return
		D=a.sha256(A.encode('utf-8','replace')).digest()
		if D in L:return
		L.add(D);E=_deobf_looks_loader(A)or _deobf_is_trivial_expression_source(A);C.append((depth,A,E,B))
	def F(blob,depth):
		D=depth;A=blob
		if M['items']>=g or D>h or A is None:return
		M['items']+=1
		if isinstance(A,str):G=A.encode('utf-8','replace');R=b's'
		elif isinstance(A,(bytes,bytearray)):G=bytes(A);R=b'b'
		else:return
		if not G or len(G)>64*1024*1024:return
		I=a.sha256(R+G).digest()
		if I in L:return
		L.add(I);M['bytes']+=len(G)
		if M['bytes']>i:return
		if isinstance(A,str):
			B=_deobf_is_source(A)
			if B is not None:
				U(B,D);J=_deobf_satanmagic_payloads(B)
				if J:
					for C in J:F(C,D+1)
					return
				N=_deobf_static_payloads(B)+_deobf_literal_payloads(B)+_deobf_rot13_payloads(B)
				for C in N[:128]:F(C,D+1)
				if not _deobf_is_trivial_expression_source(B):return
			A=G
		A=bytes(A);O=_has_pyc_header(A);W=not O and _deobf_marshaled_code(A)
		if O or W:
			for C in _deobf_pyc_constant_payloads(A)[:256]:F(C,D+1)
			K=os.path.join(E,'_satanmagic_candidate_%s.pyc'%I.hex()[:12]);S=os.path.join(E,'_satanmagic_candidate_%s.py'%I.hex()[:12])
			try:
				X=A if O else PYC_MAGIC+b'\x00'*12+A;_write(K,X);P=decompile(K,S)
				if P and os.path.isfile(P):
					try:
						Q=_read(P).decode('utf-8','replace')
						if _valid_decompiled_source(Q):U(Q,D+1);F(Q,D+1)
					except Exception:pass
				else:
					T=os.path.join(E,'_satanmagic_candidate_%s.dis.txt'%I.hex()[:12])
					if _dis_dump(K,T):H.append(T)
			except Exception:pass
			finally:
				for V in(K,S):
					try:
						if os.path.isfile(V):os.remove(V)
					except OSError:pass
		B=_deobf_is_source(A)
		if B is not None:
			U(B,D);J=_deobf_satanmagic_payloads(B)
			if J:
				for C in J:F(C,D+1)
				return
			N=_deobf_static_payloads(B)+_deobf_literal_payloads(B)+_deobf_rot13_payloads(B)
			for C in N[:128]:F(C,D+1)
			if not _deobf_is_trivial_expression_source(B):return
		for C in _deobf_bytes_variants(A):F(C,D+1)
		for C in _deobf_b64_variants(A):F(C,D+1)
		for C in _deobf_xor_variants(A):F(C,D+1)
		try:
			if len(A)<=4000000 and re.fullmatch(b'(?:[0-9a-fA-F\\s]{8,})',A):Y=binascii.unhexlify(re.sub(b'\\s+',b'',A));F(Y,D+1)
		except Exception:pass
	_emit('  deobfuscation : analyse statique couche 0');F(K,0)
	if not C:
		V='  [!] aucune source Python recuperable. Le fichier peut etre natif, chiffre, incomplet ou utiliser une transformation non prise en charge : %s'%A
		if G:V+='\n  '+'\n  '.join(G)
		if H:V+='\n  rapport bytecode : '+', '.join(H[:3])
		return V
	def j(item):B,C,D,A=item;return not D,A['structure'],A['statements'],A['nodes'],B,A['lines'],len(C),-A['dynamic_calls']
	k=sorted(C,key=lambda item:(item[0],len(item[1])));N=0;l=[]
	for(m,(p,n,q,r))in enumerate(k[:512]):b=os.path.join(E,'%s_layer%02d.py'%(B,m));_write_text(b,n);l.append(b);N+=1
	I=max(C,key=j);O=os.path.join(E,B+'_deobf.py');_write_text(O,I[1]);J=None
	try:
		o=ast.parse(I[1]);W=ast.unparse(o)+'\n'
		if W!=I[1]and _valid_decompiled_source(W):J=os.path.join(E,B+'_deobf_formatted.py');_write_text(J,W)
	except Exception:pass
	X=max(A[0]for A in C)+1;c=os.path.join(E,B+'_deobf_report.txt');D=['SATAN MAGIC - RAPPORT DE DEOBFUSCATION','Source: %s'%os.path.abspath(A),'Taille source: %s octets'%len(_read(A)),'SHA256 source originale: %s'%d,'Python analyseur: %s'%sys.version.split()[0],'Candidats Python valides: %d'%len(C),'Couches explorees: %d'%X,'Candidat retenu: profondeur %d, loader=%s'%(I[0],I[2]),'Mesures: %s'%I[3],'Taille sortie: %s octets'%len(I[1].encode('utf-8','replace')),'Sortie principale: %s'%os.path.abspath(O),'Couches conservees: %d'%N];D.extend('Note: %s'%A for A in G)
	if J:D.append('Copie reformatee AST: %s'%os.path.abspath(J))
	if H:D.append('Rapports bytecode:');D.extend('  '+os.path.abspath(A)for A in H[:50])
	D.append('Moteurs externes detectes: %s'%(', '.join(_decompiler_modules())or'aucun module decompyleur'));D.append('pycdc detecte: %s'%('oui'if _pycdc_ok()else'non'));D.append('Limites: transformations dynamiques arbitraires, code natif et chiffrement sans cle ne sont pas reconstruits.');_write_text(c,'\n'.join(D));_emit('  deobfuscation : %d couche(s), %d candidat(s) valide(s) -> %s'%(X,len(C),os.path.basename(O)));P='  DEOBFUSCATION (%d couche(s), %d candidat(s))\n  source : %s\n  sortie : %s\n  rapport : %s'%(X,len(C),A,O,c)
	if N>1:P+="\n  couches : %d fichier(s) '%s_layerXX.py'"%(N,B)
	if J:P+='\n  copie lisible : %s'%J
	if H:P+='\n  rapports bytecode supplementaires : %d'%len(H)
	return P
class TUI:
	def __init__(A):A.cfg=load_config();A.mode='menu';A.screen_title=TITLE;A.typed='';A.report='';A.ask_list=[];A.answers=[];A.sel=0;A.pending='crack';A.obf_engine=_normalize_obfuscator_engine(A.cfg.get('obfuscator','internal'));A.sel_tool=0;A.scroll=0;A.status='';A.tick=0;A._banner_cols=0;A.cols,A.rows=shutil.get_terminal_size(fallback=(120,44));A.box_w=max(40,A.cols-3);A.screen_title=TITLE;A._banner_title='SATAN MAGIC';A._banner_is_logo=True;B=max(len(A)for A in LOGO)if LOGO else 1;A.banner=list(LOGO)+(['','by @satan'.center(B)]if LOGO else[]);A.theme_name=A.cfg.get('theme')or DEFAULT_THEME;A._apply_theme(A.theme_name);A.bright=animate_float_cycle(.5,1.2,steps=100);A.options=[('Patch automatique','patch'),('Décompilation','decompile'),('Extraction des chaînes','strings'),('Mode profond (tout patcher)','deep'),('Compiler les .py avant crack','build')]
	def _apply_theme(A,name,save=False):
		A.theme_name=name if name in THEMES else DEFAULT_THEME;B=resolve_theme(A.theme_name);A.theme_box=B['box'];A.theme_accent=B['accent']
		if A.theme_name=='Rainbow':A.colors=animate_rainbow()
		else:A.colors=animate_color_cycle(B['banner'][0],B['banner'][1],steps=100)
		A.cfg['theme']=A.theme_name;A._banner_cols=0
		if save:save_config(A.cfg)
	def obfuscator_items(A):return[('SATAN MAGIC (interne)','internal',True),('PyArmor','pyarmor',_obfuscator_status('pyarmor')[0]),('Python Minifier','python-minifier',_obfuscator_status('python-minifier')[0]),('.. Retour',None,True)]
	def menu_items(A):return['[01] Cracker un fichier','[02] Dernier fichier','[03] Options','[04] Obfuscateur','[05] Deobfuscateur','[06] Theme / couleurs','[07] Quitter']
	def draw(A):
		K=shutil.get_terminal_size(fallback=(A.cols,A.rows));A.cols=max(40,K.columns);A.rows=max(12,K.lines)
		if A.mode=='done':A._draw_report();return
		A.cols=max(40,K.columns);A.rows=max(12,K.lines);G='SATAN MAGIC'if A.screen_title==TITLE else A.screen_title
		if A._banner_cols!=A.cols or A._banner_title!=G:
			if G=='SATAN MAGIC':b=max(len(A)for A in LOGO)if LOGO else 1;A.banner=list(LOGO)+(['','by @satan'.center(b)]if LOGO else[]);A._banner_is_logo=True
			else:
				A.banner=build_banner(G,'by @satan',A.cols)
				if A.banner is None:A.banner=compact_banner(G,'by @satan',min(A.cols-2,A.box_w+10))
				A._banner_is_logo=False
			A._banner_cols=A.cols;A._banner_title=G
		A.box_w=max(40,A.cols-3);c,d,e=next(A.colors);V=next(A.bright);A.tick+=1
		if A.mode=='options':
			E=[]
			for(O,L)in A.options:E.append(('[x] 'if A.cfg.get(L)else'[ ] ')+O)
			E.append('.. Retour');H=A.sel_tool
		elif A.mode=='theme':
			E=[]
			for W in THEMES:E.append(('[•] 'if W==A.theme_name else'[ ] ')+W)
			E.append('.. Retour');H=A.sel_tool
		elif A.mode=='obf_engine':
			E=[]
			for(O,L,f)in A.obfuscator_items():g=''if L is None else' [disponible]'if f else' [non installe]';h=L==A.obf_engine;E.append(('[•] 'if h else'[ ] ')+O+g)
			H=A.sel_tool
		else:E=A.menu_items();H=A.sel
		I=len(E)+2;J=build_box(A.screen_title,E,A.box_w,I)
		if A.mode in('menu','options','theme','obf_engine')and 0<=H<len(J)-2:
			P=2+H
			if P<len(J):J[P]='▶'+J[P][1:]
		X=A.rows-1;Y=I+3;M=2 if A.mode=='input'else 1;D=list(A.banner or[]);Q=compact_banner(G,'by @satan',min(A.cols-2,A.box_w+10));i=D[3:13]+([D[14]]if len(D)>14 else[])if len(D)>=13 else D;j=D[3:13]if len(D)>=13 else D
		def F(cand,rsv):return len(cand)+Y+rsv<=X
		if getattr(A,'_banner_is_logo',False):
			k=max(len(A)for A in LOGO)if LOGO else 1;Z=list(LOGO)+['by @satan'.center(k)];a=list(LOGO)
			if F(D,M):B=D
			elif F(Z,M):B=Z
			elif F(a,0):B=a
			elif F(Q,0):B=Q
			else:B=[]
		else:
			B=D
			if not F(B,M):B=i
			if not F(B,M):B=j
			if not F(B,0):B=Q
			if not F(B,0):B=[]
		R=max(0,X-(len(B)+Y));l=[True]*(2*(A.box_w+I-2));m=[[adjust_brightness(A,1.7-V)for A in gradient(A.theme_box[0],A.theme_box[1],I+2)]];n=render_frame(B,J,rgb_escape(c,d,e),l,A.box_w,I,2,2,m,0,A.tick,(V-.5)/.7,0);C=[]
		if A.mode=='busy':
			o='.'*(1+A.tick%3);p=max(4,R);S=max(24,min(A.cols-8,76));C=['  '+rgb_escape(0,255,255)+A.status+o+reset_color()];C.append('  +-- CRACK LOG '+'-'*max(0,S-16)+'+');q=LIVE_LINES[-max(1,p-4):]
			for r in q:C.append('  | '+fit_line(r.strip(),S-4))
			C.append('  +'+'-'*max(0,S-3)+'+')
		elif A.mode=='input':s=A.ask_list[min(len(A.answers),len(A.ask_list)-1)]if A.ask_list else'';C=['  '+rgb_escape(0,255,255)+s+' :'+reset_color()+' '+A.typed+'█','  Entrée valider   Échap annuler']
		elif A.mode=='done':
			N=A.report.split('\n');T=max(1,R-2);A.scroll=max(0,min(A.scroll,max(0,len(N)-T)));U=N[A.scroll:A.scroll+T]
			if len(N)>T:U.append('  ... %d/%d lignes (↑↓ défiler)'%(A.scroll+len(U),len(N)))
			C=[fit_line(B,A.cols-2)for B in U];C.append('  [Entrée] retour   [Q] quitter')
		elif A.mode=='options':C=['  ↑↓ choisir   Entrée basculer   Échap retour']
		elif A.mode=='theme':C=['  ↑↓ choisir   Entrée appliquer   Échap retour']
		elif A.mode=='obf_engine':C=['  ↑↓ choisir   Entrée selectionner   Échap retour']
		else:C=['  ↑↓ naviguer   Entrée valider   Q quitter']
		C=C[:R];t='\n'+'\n'.join(C)if C else'';paint(n,t,A.cols)
	def _draw_report(A):
		"Rapport plein écran : la boîte de menu n'a plus besoin de place.";next(A.colors);next(A.bright);A.tick+=1;C=A.report.split('\n');E=A.rows-2;G=compact_banner(A.screen_title,'by @satan',min(A.cols-2,A.box_w+10));H=G if len(G)+8<=E else[];I=max(1,E-len(H)-2-1);D=I;A.scroll=max(0,min(A.scroll,max(0,len(C)-D)));J=C[A.scroll:A.scroll+D];K=rgb_escape(*A.theme_accent);F='── RAPPORT ';F+='─'*max(0,min(A.cols-len(F)-12,44));B=list(H)
		if B:B.append('')
		B.append('  '+K+F+reset_color());B.extend(fit_line(B,A.cols-2)for B in J);L=min(A.scroll+D,len(C));M='%d/%d '%(L,len(C))if len(C)>D else'';B.append('  %s[Entrée] retour   [Q] quitter   ↑↓ défiler%s'%(dim(M),''));B=B[:max(1,E)];paint('\n'.join(B),'',A.cols)
	def start_crack(A,target):B=target;B=normalize_path(B);C=LiveLog();A.run_job(lambda:crack(B,OUT_DIR,patch=A.cfg.get('patch',True),decompile_mods=A.cfg.get('decompile',True),strings=A.cfg.get('strings',True),deep=A.cfg.get('deep',False),max_hits=A.cfg.get('max_hits',25),build=A.cfg.get('build',False),report=C))
	def run_job(A,fn):
		del LIVE_LINES[:];B=queue.Queue()
		def E():
			try:B.put(('ok',fn()))
			except BaseException as A:B.put(('err',A))
		D=threading.Thread(target=E,daemon=True);A.mode='busy';A.status='Traitement en cours';D.start()
		while D.is_alive():A.draw();time.sleep(.08)
		F,C=B.get();A.mode='done';A.scroll=0
		if F=='ok':A.report=C or'(vide)'
		else:A.report='  [!] %s : %s'%(type(C).__name__,C)
	def handle_input(A,ch):
		B=ch
		if B=='\x1b':A.mode='menu';A.screen_title=TITLE;A.ask_list=[];A.answers=[];A.typed='';return
		if B in('\r','\n'):
			A.answers.append(A.typed.strip().strip('"').strip("'"));A.typed=''
			if len(A.answers)>=len(A.ask_list):
				C=A.answers[0];A.cfg['last_target']=C;D=A.cfg.setdefault('history',[]);D.insert(0,C);A.cfg['history']=D[:10];save_config(A.cfg);A.answers=[];A.ask_list=[]
				if A.pending=='obf':A.cfg['obfuscator']=A.obf_engine;save_config(A.cfg);A.run_job(lambda t=C,e=A.obf_engine,l=A.cfg.get('obfuscation_layers',2),z=A.cfg.get('obfuscation_target_size'):obfuscate_file(t,OUT_DIR,layers=l,engine=e,target_size=z))
				elif A.pending=='deobf':A.run_job(lambda t=C:deobfuscate_file(t,OUT_DIR))
				else:A.start_crack(C)
			return
		if B in('\x08','\x7f'):A.typed=A.typed[:-1];return
		if B>=' ':A.typed+=B
	def run(A):
		clear_screen();ascii_glitch_intro(A.banner,.9)
		while True:
			A.draw()
			if msvcrt is None:B=sys.stdin.read(1)
			else:
				if not msvcrt.kbhit():time.sleep(.05);continue
				B=msvcrt.getwch()
			if B=='':time.sleep(.05);continue
			if B=='\x03':return
			if A.mode=='busy':continue
			if A.mode=='input':
				if B in('\x00','à'):
					if msvcrt:msvcrt.getwch()
					continue
				A.handle_input(B);continue
			if A.mode=='done':
				if B in('\r','\n',' '):A.mode='menu';A.screen_title=TITLE
				elif B in('q','Q'):return
				elif B in('\x00','à'):
					C=msvcrt.getwch()if msvcrt else''
					if C=='H':A.scroll=max(0,A.scroll-1)
					elif C=='P':A.scroll+=1
				continue
			if A.mode in('options','theme','obf_engine'):
				if A.mode=='options':E=len(A.options)
				elif A.mode=='theme':E=len(THEMES)
				else:E=len(A.obfuscator_items())-1
				if B in('\x00','à'):
					C=msvcrt.getwch()if msvcrt else''
					if C=='H':A.sel_tool=(A.sel_tool-1)%max(1,E+1)
					elif C=='P':A.sel_tool=(A.sel_tool+1)%max(1,E+1)
				elif B in('\x1b','q','Q'):A.mode='menu';A.screen_title=TITLE
				elif B in('\r','\n'):
					if A.mode=='options':
						if A.sel_tool<len(A.options):M,H=A.options[A.sel_tool];A.cfg[H]=not A.cfg.get(H,False);save_config(A.cfg)
						else:A.mode='menu';A.screen_title=TITLE
					elif A.mode=='theme':
						D=list(THEMES)
						if A.sel_tool<len(D):A._apply_theme(D[A.sel_tool],save=True)
						else:A.mode='menu';A.screen_title=TITLE
					elif A.mode=='obf_engine':
						I=A.obfuscator_items()
						if A.sel_tool<len(I)-1:J,K,N=I[A.sel_tool];A.obf_engine=K;A.pending='obf';A.screen_title='OBFUSCATEUR';A.ask_list,A.answers,A.typed,A.mode=['Chemin du fichier .py a obfusquer (%s)'%J],[],'','input'
						else:A.mode='menu';A.screen_title=TITLE
				continue
			if B in('\x00','à'):
				C=msvcrt.getwch()if msvcrt else''
				if C=='H':A.sel=(A.sel-1)%len(A.menu_items())
				elif C=='P':A.sel=(A.sel+1)%len(A.menu_items())
				continue
			F=B.lower()
			if F in('w','k'):A.sel=(A.sel-1)%len(A.menu_items())
			elif F in('s','j'):A.sel=(A.sel+1)%len(A.menu_items())
			elif F=='t':D=list(THEMES);L=(D.index(A.theme_name)+1)%len(D)if A.theme_name in D else 0;A._apply_theme(D[L],save=True)
			elif F=='q':return
			elif B in('\r','\n'):
				if A.sel==0:A.screen_title='CRACKER';A.pending='crack';A.ask_list,A.answers,A.typed,A.mode=['Chemin (fichier, .py, dossier)'],[],'','input'
				elif A.sel==1:
					A.screen_title='CRACKER';G=A.cfg.get('last_target')or''
					if G and os.path.exists(normalize_path(G)):A.start_crack(G)
					else:A.report='  [!] Aucun fichier précédent valide.';A.mode='done'
				elif A.sel==2:A.screen_title='OPTIONS';A.sel_tool=0;A.mode='options'
				elif A.sel==3:A.screen_title='CHOISIR OBFUSCATEUR';A.sel_tool=0;A.mode='obf_engine'
				elif A.sel==4:A.screen_title='DEOBFUSCATEUR';A.pending='deobf';A.ask_list,A.answers,A.typed,A.mode=['Chemin du fichier Python a deobfusquer'],[],'','input'
				elif A.sel==5:A.screen_title='THEME';A.sel_tool=list(THEMES).index(A.theme_name)if A.theme_name in THEMES else 0;A.mode='theme'
				else:return
def run_tui():
	setup_console();A=TUI()
	try:A.run()
	except KeyboardInterrupt:pass
	finally:restore_console()
def build_parser():A=argparse.ArgumentParser(prog='message.py',description='SATAN MAGIC v%s — analyse / extraction / patch'%VERSION,epilog='Sans argument : interface animée. Avec une cible : mode CLI.',formatter_class=argparse.RawDescriptionHelpFormatter);A.add_argument('target',nargs='?',help='fichier à analyser (.exe, .py, .pyc, .zip, .pyz)');A.add_argument('-o','--out',default=None,help='dossier de sortie (défaut : tool/satanmagic/out)');A.add_argument('--patch',dest='patch',action='store_true',default=True,help='active le patch (défaut)');A.add_argument('--no-patch',dest='patch',action='store_false',help='désactive le patch');A.add_argument('--no-decompile',dest='decompile',action='store_false',default=True,help='désactive la décompilation');A.add_argument('--no-strings',dest='strings',action='store_false',default=True,help='désactive le dump de chaînes');A.add_argument('--deep',action='store_true',help='mode profond : patche et analyse tous les modules, pas seulement les suspects');A.add_argument('--build',action='store_true',help='compile la cible (.py ou dossier) en exe puis la cracke');A.add_argument('--onedir',action='store_true',help='build en dossier au lieu de onefile');A.add_argument('--windowed',action='store_true',help='build sans console');A.add_argument('--build-arg',action='append',default=[],metavar='ARG',help='argument supplémentaire pour PyInstaller (répétable)');A.add_argument('--max-hits',type=int,default=25,help='nombre max de pistes (défaut 25)');A.add_argument('--swap',action='append',default=[],metavar='OLD=NEW',help='remplacement supplémentaire (même longueur) — répétable');A.add_argument('--scan',metavar='DIR',help='scanne un dossier (chasse aux licences)');A.add_argument('--fixdir',metavar='DIR',help='genere main.py + crack_<nom>/ + source_<nom>/ + source.py');A.add_argument('--deobf',action='store_true',help='force la deobfuscation de la cible (.py)');A.add_argument('--obfuscate',action='store_true',help='obfusque la source Python cible');A.add_argument('--obfuscator',type=_normalize_obfuscator_engine,choices=('internal','pyarmor','python-minifier'),default='internal',help='moteur d obfuscation (defaut: internal)');A.add_argument('--layers',type=int,default=2,help='profil de transformation locale (1 a 6)');A.add_argument('--target-size',default=None,metavar='TAILLE',help='taille finale minimale du .py genere (ex. 500ko, 1mo, 5mo; max 64mo)');A.add_argument('--theme',metavar='NOM',help='choisit le theme de couleurs (voir --themes)');A.add_argument('--themes',action='store_true',help='liste les themes disponibles');A.add_argument('--json',action='store_true',help='sortie JSON');A.add_argument('--no-color',action='store_true',help='désactive les couleurs');A.add_argument('--version',action='version',version='SATAN MAGIC %s'%VERSION);return A
def parse_swaps(pairs):
	B=[]
	for A in pairs:
		if'='not in A:print('  [!] --swap ignoré (format OLD=NEW) : %s'%A,file=sys.stderr);continue
		E,F=A.split('=',1);C,D=E.encode('latin-1','replace'),F.encode('latin-1','replace')
		if len(C)!=len(D):print('  [!] --swap ignoré (longueurs différentes) : %s'%A,file=sys.stderr);continue
		B.append((C,D))
	return B
def cli(argv):
	global COLOR;A=build_parser().parse_args(argv)
	if A.no_color:COLOR=False
	setup_console()
	if A.themes:
		for(I,J)in enumerate(THEMES,1):print('  [%02d] %s'%(I,J))
		return 0
	if A.theme:D=load_config();D['theme']=A.theme if A.theme in THEMES else DEFAULT_THEME;save_config(D)
	if A.fixdir:
		B=normalize_path(A.fixdir)
		if not os.path.isdir(B):print('  [!] dossier introuvable : %s'%B);return 1
		K=fix_packages(os.path.join(B,'_pyc'));L=merge_native(B);E=0
		try:clean_junk(B);E=verify_dossier(B)
		except Exception:pass
		write_launcher(B)
		try:C=organize_output(B,os.path.basename(B))
		except Exception:C=None
		print('  reorganise (%d) + natifs (%d) + malformes (%d) + main.py -> %s'%(K,L,E,B))
		if C:print('  crack    : %s'%C['crack']);print('  source   : %s'%C['source']);print('  source.py: %s'%C['source_py'])
		return 0
	if A.scan:
		for F in scan_dir(A.scan,A.max_hits):print(F if COLOR else F)
		return 0
	if not A.target:run_tui();return 0
	if A.deobf and A.obfuscate:print('  [!] --deobf et --obfuscate ne peuvent pas etre utilises ensemble.');return 2
	if A.deobf:print(deobfuscate_file(A.target,A.out));return 0
	if A.obfuscate:print(obfuscate_file(A.target,A.out,layers=A.layers,engine=A.obfuscator,target_size=A.target_size));return 0
	M=parse_swaps(A.swap);N=[];O=time.time();G=crack(A.target,A.out,patch=A.patch,decompile_mods=A.decompile,strings=A.strings,deep=A.deep,max_hits=A.max_hits,swaps=M,report=N,build=A.build,onefile=not A.onedir,windowed=A.windowed,build_args=A.build_arg);H=time.time()-O
	if A.json:P={'target':A.target,'out':A.out or OUT_DIR,'elapsed':round(H,2),'lines':G.split('\n')};print(json.dumps(P,indent=2,ensure_ascii=False))
	else:print(G);print('  terminé en %.2fs'%H)
	return 0
def main():
	setup_console()
	try:return cli(sys.argv[1:])
	except KeyboardInterrupt:return 130
	except Exception:traceback.print_exc();return 1
	finally:restore_console()
if __name__=='__main__':sys.exit(main())
