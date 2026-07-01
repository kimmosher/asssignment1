#===================
#Task 1: Diary
#===================

try: 
   diary_file = open ("diary.txt", "a",)
   new_line = input ("What happended today? ")      
   while new_line.strip() != "done for now":
      diary_file.write(new_line + "\n") 
      new_line = input("What else? ")
except Exception as e:
   trace_back = traceback.extract_tb(e.__traceback__)
   stack_trace = list()
   for trace in trace_back:
      stack_trace.append(f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}')
   print(f"Exception type: {type(e).__name__}")
   message = str(e)
   if message:
      print(f"Exception message: {message}")
   print(f"Stack trace: {stack_trace}")
 