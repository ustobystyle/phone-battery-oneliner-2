"""Entry for make.fun bounty: What Your Phone Battery Really Thinks of You."""
import os
LINE = 'Three percent left, and you spent me on 400 photos of a sunset you never looked at again. Bold life strategy.'
def main():
    out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output"); os.makedirs(out,exist_ok=True)
    open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(LINE+"\n")
    print(LINE)
if __name__=="__main__": main()
