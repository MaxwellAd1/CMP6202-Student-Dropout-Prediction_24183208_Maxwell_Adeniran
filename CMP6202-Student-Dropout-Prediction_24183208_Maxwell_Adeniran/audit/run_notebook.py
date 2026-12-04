from pathlib import Path
import os, sys, json
import nbformat
from nbclient import NotebookClient

root=Path(__file__).resolve().parents[1]
kernel=root/'.jupyter/kernels/cmp6202'
kernel.mkdir(parents=True,exist_ok=True)
(kernel/'kernel.json').write_text(json.dumps({'argv':[sys.executable,'-m','ipykernel_launcher','-f','{connection_file}'],'display_name':'CMP6202 Python','language':'python'}),encoding='utf-8')
os.environ['JUPYTER_PATH']=str(root/'.jupyter')
os.environ['MPLCONFIGDIR']=str(root/'.mplconfig')
os.environ['IPYTHONDIR']=str(root/'.ipython')
os.environ['OMP_NUM_THREADS']='2'
os.environ['OPENBLAS_NUM_THREADS']='2'
path=root/'CMP6202_Student_Dropout_Prediction_Completed.ipynb'
nb=nbformat.read(path,as_version=4)
def log_start(cell,cell_index):
    print(f'Executing cell {cell_index}: '+cell.source.splitlines()[-1][:90],flush=True)
client=NotebookClient(nb,timeout=1200,kernel_name='cmp6202',resources={'metadata':{'path':str(root)}},on_cell_start=log_start)
try:
    client.execute()
finally:
    nbformat.write(nb,path)
print('Notebook execution completed.',flush=True)
