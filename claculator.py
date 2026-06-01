from math import sin ,cos, tan,radians
from unittest import result
a=float(input ("enter the value of a"))
b=float(input ("enter the value of b"))
c= input ("""caculator
            Addition
            Substration
            Multiplication
            Division
            Exponent
            sin 
            cos
            tan
            cot
            sec
            cosec
            
            """)
match c :
    case 'Addition' : print(a+b)
    case "Substraction":print(a-b)
    case "Multiplication":print(a*b)
    case "Division" :print(a/b)
    case "Exponent" :print(a**b)
    case "sin":print(sin(radians(a)))
    case "cos":print(cos(radians(a)))
    case "tan":print(tan(radians(a)))
    case "cot":print(1/tan(radians(a)))
    case "cosec":print(1/sin(radians(a)))
    case "sec":print(1/cos(radians(a)))
