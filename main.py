styl = "d" # D/E
msg = """
t
e
s
t
e
 
u
m
"""
MSG = """
00001
00001
00001
00001
01001
00000
00000
00000
00000
00000
00000
00000
00000
00000
00000
00000
00000
00000
00000
00000
00000
00000
00000
00000
00000
00000
"""

dt = [
"00001",
"00010",
"00011",
"00100",
"00101",
"00110",
"00111",
"01000",
"01001",
"01010",
"01011",
"01100",
"01101",
"01110",
"01111",
"10001",
"10010",
"10011",
"10100",
"10101",
"10110",
"10111",
"11000",
"11001",
"11010",
"11011",
]

def INIT(MESSAGE=MSG, message=msg, styl="e"):
	def dc():
		conv=[]
		for word in MESSAGE.split():
			if word == dt[0]:
				conv.append("a")
				
			elif word == dt[1]:
				conv.append("b")
				
			elif word == dt[2]:
				conv.append("c")
				
			elif word == dt[3]:
				conv.append("d")
				
			elif word == dt[4]:
				conv.append("e")
				
			elif word == dt[5]:
				conv.append("f")
				
			elif word == dt[6]:
				conv.append("g")
				
			elif word == dt[7]:
				conv.append("h")
				
			elif word == dt[8]:
				conv.append("i")
				
			elif word == dt[9]:
				conv.append("j")
				
			elif word == dt[10]:
				conv.append("k")
				
			elif word == dt[11]:
				conv.append("l")
				
			elif word == dt[12]:
				conv.append("m")
				
			elif word == dt[13]:
				conv.append("n")
				
			elif word == dt[14]:
				conv.append("o")
				
			elif word == dt[15]:
				conv.append("p")
				
			elif word == dt[16]:
				conv.append("q")
				
			elif word == dt[17]:
				conv.append("r")
				
			elif word == dt[18]:
				conv.append("s")
				
			elif word == dt[19]:
				conv.append("t")
				
			elif word == dt[20]:
				conv.append("u")
				
			elif word == dt[21]:
				conv.append("v")
				
			elif word == dt[22]:
				conv.append("w")
				
			elif word == dt[23]:
				conv.append("x")
				
			elif word == dt[24]:
				conv.append("y")
				
			elif word == dt[25]:
				conv.append("z")
		print(conv)
		conv=[]
	def ec():
		conv=[]
		for word in message.split():
			if word == "a":
				conv.append(dt[0])
				
			elif word == "b":
				conv.append(dt[1])
				
			elif word == "c":
				conv.append(dt[2])
				
			elif word == "d":
				conv.append(dt[3])
				
			elif word == "e":
				conv.append(dt[4])
				
			elif word == "f":
				conv.append(dt[5])
				
			elif word == "g":
				conv.append(dt[6])
				
			elif word == "h":
				conv.append(dt[7])
				
			elif word == "i":
				conv.append(dt[8])
				
			elif word == "j":
				conv.append(dt[9])
				
			elif word == "k":
				conv.append(dt[10])
				
			elif word == "l":
				conv.append(dt[11])
				
			elif word == "m":
				conv.append(dt[12])
				
			elif word == "n":
				conv.append(dt[13])
				
			elif word == "o":
				conv.append(dt[14])
				
			elif word == "p":
				conv.append(dt[15])
				
			elif word == "q":
				conv.append(dt[16])
				
			elif word == "r":
				conv.append(dt[17])
				
			elif word == "s":
				conv.append(dt[18])
				
			elif word == "t":
				conv.append(dt[19])
				
			elif word == "u":
				conv.append(dt[20])
				
			elif word == "v":
				conv.append(dt[21])
				
			elif word == "w":
				conv.append(dt[22])
				
			elif word == "x":
				conv.append(dt[23])
				
			elif word == "y":
				conv.append(dt[24])
				
			elif word == "z":
				conv.append(dt[25])
				
		print(conv)
		conv=[]
		
	if styl.lower() == "d":
		dc()
	elif styl.lower() == "e":
		ec()
	else:
		print("erro de formatação. por favor consulte o desenvolvedor.")
	INIT(MESSAGE, message, styl)
#INIT(input("MENSAGEM DC (deve ser parecido a MSG):\n"),input("MENSAGEM EC (deve ser parecido a msg)\n"),input("METODO (D/E):\n"))
