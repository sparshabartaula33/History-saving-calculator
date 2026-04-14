import os

History_file = f"{"History_saving_calculator"}/{"history.txt"}"
if not os.path.exists(History_file):
  with open(History_file,"w") as f:
    f.close()

def show_history():
    with open(History_file,"r") as f:
        lines = f.readlines()
        if (len(lines) == 0): 
          print("No history here")
        else:
          for line in lines:
           print(line.strip())
    
def clear_history():
   with open(History_file,"w") as f:
      
    print("History Cleared!")

def save_to_history(equation,result):
  with open(History_file,"a") as f:
    f.write(equation + "=" "" + str(result) + "\n")

def calculate(user_input):
  parts = user_input.split()
  if(len(parts)!=3):
    print("Invalid input. Use (eg. 2+2)")
    return
  num =float(parts[0])
  op = parts[1]
  num2 = float(parts[2])
  if(op=='+'):
    result = num +num2
  elif(op=="-"):
    result = num-num2
  elif(op=="*"):
    result = num*num2
  elif(op=="/"):
    if(num2==0):
      print("you cannot divide by 0 \n")
      return
    result = num/num2
  else:
    print("invalid operator Use + = / * " )
    return
  print("Result:",result)
  save_to_history(user_input,result)

def main():
  print("---History Saving Calculator--")

  while True:
    user_ = input("Enter calculations(+ - * / ) or command (history ,clear , exit)")

    if( user_=='history'): 
      show_history()
    elif(user_=='clear'):
      clear_history()
    elif(user_=='exit'):
      print("!byee")
      break
    else:
      calculate(user_)
main()
  
    


  


      

