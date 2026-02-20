import os
import shutil
import sys
from copystatic import copy_files_recursive
from gencontent import generate_pages_recursive

def main():
    # Grab basepath from CLI args, default to "/"
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]

    source_static = "./static"
    dest_public = "./docs"  # Changed from public to docs
    content_path = "./content"
    template_path = "template.html"
    
    print(f"Building for basepath: {basepath}")

    if os.path.exists(dest_public):
        shutil.rmtree(dest_public)
    
    copy_files_recursive(source_static, dest_public)
    generate_pages_recursive(content_path, template_path, dest_public, basepath)

if __name__ == "__main__":
    main()