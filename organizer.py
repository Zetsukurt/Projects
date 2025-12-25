#automatic folder creator
#READ: MAKE SURE TO RUN THE PY IN THE DIRECTORY YOU PLACED IT WHEN USING CMD    
import os
import shutil

#define categories of files

Categories = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".ico"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv",],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Audio": [".mp3", ".wav", ".flac", ".m4a"],
    "Video": [".mp4", ".mkv", ".mov", ".avi"],
    "Programs": [".exe", ".msi", ".bat", ".sh"],
    "Coding": [".py", ".html", ".css", ".js", ".cpp", ".java"]
}


#check if file exists, if it does, add a count to avoid ovrwriting
def get_unique_path(path):


    #returns the "filename" & "file type"
    filename, extension = os.path.splitext(path)
    count = 1
    while os.path.exists(path):
        path = f"{filename}_{count}{extension}"
        count += 1
    return path

#ensures that the path is absolute
def organize_folder(target_path):

    target_path = os.path.abspath(target_path)

    #checks if the path to the file exists
    if not os.path.exists(target_path):
        print(f"Error, the path {target_path} does not exists.")
        return
    
    #counts how many files moved in a folder
    stats = {categ: 0 for categ in Categories}
    stats["Misceallaneous"] = 0
    
    
    print(f"Organizing: {target_path}...")
    print()
    #iterate through the files
    for filename in os.listdir(target_path):
        file_path = os.path.join(target_path, filename)

        #IMPORTANT do not remove this it checks if it is a folder or "this" script, if so it skips it
        if os.path.isdir(file_path) or filename == os.path.basename(__file__):
            continue

        _, extension = os.path.splitext(filename)
        extension = extension.lower()
        
        #find the correct category and place corresponding file
        destination_folder = "Misceallaneous"
        for category, extensions in Categories.items():
            if extension in extensions:
                destination_folder = category
                break

        #files that are in the correct place, do not move it
        if extension == "":
            continue

        folder_path = os.path.join(target_path, destination_folder)

        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
            print()
            print(f"Created folder: {destination_folder}")
            print()
        
        #check duplicates lang
        final_dest = os.path.join(folder_path, filename)
        final_dest = get_unique_path(final_dest)

        try:
            shutil.move(file_path, final_dest)
            stats[destination_folder] += 1
            print(f"Moved: {filename} -> {destination_folder}")

            with open("organizer_log.txt", "a") as log:
                log.write(f"MOVED: {filename} TO {destination_folder} | PATH {final_dest}\n")
        except Exception as e:
            print(f"Error moving {filename}: {e}")
    
    #prints the summary
    print("-" * 25)
    print("Organization Summary")
    print("-" * 25)
    total_moved = sum(stats.values())
    for category, count in stats.items():
        if count > 0:
            print(f"{category:<15}: # of FILES MOVED - {count}")
    print("-" * 50)
    print(f"Total files moved: {total_moved}\n")


if __name__ == "__main__":
    #you can change this into your preferred target folder
    print("-" * 40)
    target_folder = input("Enter your preferred Target Path: ").strip('"')
    
    organize_folder(target_folder)
    print("\nOrganization complete!")

#
#
