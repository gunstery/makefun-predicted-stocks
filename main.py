# predicted-stocks entrypoint: copy bind receipt to output
import os, shutil
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PREDICTED.json")
dst_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(dst_dir, exist_ok=True)
shutil.copyfile(src, os.path.join(dst_dir, "PREDICTED.json"))
print("PREDICTED.json copied")
