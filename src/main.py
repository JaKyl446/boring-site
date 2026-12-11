#!/usr/bin/env python3
import os, shutil

def main():
    sync_directories()

def sync_directories(source="static", dest="public"):
    s = os.path.abspath(source)
    d = os.path.abspath(dest)
    if not os.path.isdir(s):
        print(f"Source path ({s}) doesn't exist")
        return
    if not os.path.isdir(d):
        print(f"Destination path ({d}) doesn't exist")
        return
    if os.listdir(d):
        print(f"Cleaning: \"{d}\"")
        shutil.rmtree(d)
        os.mkdir(d)
    sync_directories_r(s, d)

def sync_directories_r(source, dest):
    ls = os.listdir(source)
    for f in ls:
        s = os.path.join(source, f)
        if os.path.isdir(s):
            next_dest = os.path.join(dest, f)
            print(f"mkdir: {next_dest}")
            os.mkdir(next_dest)
            sync_directories_r(s, next_dest)
        elif os.path.isfile(s):
            d = os.path.join(dest, f)
            print(f"copy: \"{s}\" -> \"{d}\"")
            shutil.copy(s, d, follow_symlinks=False)
        else:
            print(f"Warning: \"{f}\" is neither regular file or directory")
    

if __name__ == "__main__":
    main()
