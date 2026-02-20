import os
import shutil
from copystatic import copy_files_recursive
from gencontent import generate_pages_recursive

def main():
    source_static = "./static"
    dest_public = "./public"
    content_path = "./content"
    template_path = "template.html"
    
    print("Cleaning public directory...")
    if os.path.exists(dest_public):
        shutil.rmtree(dest_public)
    
    print("Copying static files...")
    copy_files_recursive(source_static, dest_public)

    print("Generating pages recursively...")
    generate_pages_recursive(content_path, template_path, dest_public)

if __name__ == "__main__":
    main()