##########
print("⚠️ EDUCATIONAL USE ONLY")
print("Unauthorized use of this tool is illegal.")
print("Use only on files you own or have permission to test.\n")
###########

print("hi! There from:")#for cool creation go to:https://patorjk.com/software/taag/

print("""
      ___           ___           ___           ___           ___            ___   
    /\__\         /\  \         /\__\         /\  \         /\  \          /\  \  
   /::|  |       /::\  \       /:/  /        /::\  \       /::\  \         \:\  \ 
  /:|:|  |      /:/\:\  \     /:/__/        /:/\:\  \     /:/\:\  \    ___ /::\__\
 /:/|:|__|__   /::\~\:\  \   /::\  \ ___   /::\~\:\  \   /::\~\:\  \  /\  /:/\/__/
/:/ |::::\__\ /:/\:\ \:\__\ /:/\:\  /\__\ /:/\:\ \:\__\ /:/\:\ \:\__\ \:\/:/  /   
\/__/~~/:/  / \:\~\:\ \/__/ \/__\:\/:/  / \/_|::\/:/  / \/__\:\/:/  /  \::/  /    
      /:/  /   \:\ \:\__\        \::/  /     |:|::/  /       \::/  /    \/__/     
     /:/  /     \:\ \/__/        /:/  /      |:|\/__/        /:/  /               
    /:/  /       \:\__\         /:/  /       |:|  |         /:/  /                
    \/__/         \/__/         \/__/         \|__|         \/__/                 
                                                                                  
""")
print("scriptkiidie for you :[")
filename = input("filename with extention:")
options=input("0.Help\n1.Rar\n2.Zip\n3.7-zip\n4.exit\ninput here:")



def Zip_extract():
    
    import subprocess
    import os
    import zipfile

    output_folder = "extracted_files"
    os.makedirs(output_folder, exist_ok=True)

    # Try extracting without password first
    try:
        with zipfile.ZipFile(filename, "r") as zip_ref:
            zip_ref.extractall(output_folder)
        print("✅ Extracted successfully (no password needed).")
        return
    except RuntimeError:
        # Password required — use 7-Zip brute-force with password list
        pass
    except FileNotFoundError:
        print(f"❌ ZIP file not found: {filename}")
        return

    # Ask user for password file
    password_file_path = input("Input the name or path of password file: ").strip()

    # Read passwords from file
    try:
        with open(password_file_path, "r", encoding="utf-8") as f:
            passwords = [p.strip() for p in f if p.strip()]
    except FileNotFoundError:
        print(f"❌ Password file not found: {password_file_path}")
        return

    # Try each password using 7-Zip
    for password in passwords:
        print(f"Trying password: {password}")
        result = subprocess.run([
            r"C:\Program Files\7-Zip\7z.exe",  # adjust if needed
            "x",                               # extract command
            f"-p{password}",                    # password
            f"-o{output_folder}",               # output folder
            filename,
            "-y"                                # assume Yes to all prompts
        ], capture_output=True, text=True)

        if result.returncode == 0:
            print(f"✅ Success! Password is: {password}")
            return

    print("❌ All passwords tried. None worked.")

    
        
    
    
  

    
            
        
           
        
def Seven_zip():
    

    import py7zr
    try:
        
        #open7z for reading and extrect
        with py7zr.SevenZipFile(filename, "r") as archive:
            archive.extractall(path='extracted_files')
    except py7zr.exceptions.PasswordRequired:
        #If Password error arises
        password_file_path = input("Input The name or path of Password File: ")
        output_folder = "extracted_files"
        
        #open the file with password
        try:
            with open(password_file_path, "r") as password_ref:
                passwords = [line.strip() for line in password_ref]
        except:
            print(f"{password_file_path} not fount")
        for password in passwords:
            print(f"Trying password: {password}")
            try:
                with py7zr.SevenZipFile(filename, "r", password=password) as archive:
                    archive.extractall(path=output_folder)
                    print(f"✅ Success! Password is: {password}")
                    return
            
            except:
                print("Password didn't work:-[")
                        
    
    except :
            print(f"{filename} or Password file Not Found!!! \nplease run the script again with correct name \nif error occured please contact Mehraj :-)")

                        
            
def Rar_File():
    
    import rarfile#import lib for rar file
    import subprocess#import subprocess as just using password with rar file causing error
    import os#3os importact as we are running process

    rarfile.UNRAR_TOOL = r"C:\Program Files\WinRAR\UnRAR.exe"
    #Unrar tool is used to unrar the rar file
    try:
        with rarfile.RarFile(filename, "r") as rar_Ref:
            #Open file and Unrar and extract it only work if not password error
            rar_Ref.extractall('extracted_files')

    except rarfile.PasswordRequired:
        password_file_path = input("Input name or path of password file: ")

        output_folder = "extracted_files"
        os.makedirs(output_folder, exist_ok=True)

        with open(password_file_path, "r") as password_ref:
            passwords = [line.strip() for line in password_ref]

        for password in password_file_path:
            print(f"Trying password: {password}")
            #opeaning that folder using gui and running each password in password list
            result = subprocess.run([
                r"C:\Program Files\WinRAR\WinRAR.exe",
                "x",
                f"-p{password}",
                filename,
                output_folder
            ], capture_output=True, text=True)

            if result.returncode == 0:
                print(f"✅ Success! Password is: {password}")
                return

        print("❌ All passwords tried. None worked.")
    except :
        print(f"{filename} Not Found!!! \nplease run the script again with correct name \nif error occured please contact Mehraj :-)" )
        
        
if options == "0": 
    help()
elif options == "1":
    Rar_File()
elif options == "2":
    Rar_File()
elif options == "3":
    Seven_zip()
elif options == "4":
    print("Thankyou GOAT!! Virat Kholi \nYou're not a GOAT!!HAHAHA.")
    exit()        
      
        

    
    

              
              
              
              
              
              
