from pathlib import Path
import sys
root=Path(__file__).resolve().parent
read=lambda name:(root/name).read_text(encoding='utf-8')
script=read('engine.js')+'\n'+read('investigation.js')+'\n'+read('baseline-data.js')+'\n'+read('baseline.js')+'\n'+read('app.js')
assert '</script' not in script.lower()
output=Path(sys.argv[1] if len(sys.argv)>1 else 'sap-secops-central-operations-v33.html')
output.write_text(read('index.html').replace('/* STYLE */',read('css.css')).replace('/* SCRIPT */',script), encoding='utf-8')
print(output)
